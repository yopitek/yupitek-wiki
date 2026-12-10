#!/usr/bin/env python3
"""Convert all zh-TW wiki md files from simplified/mixed text to Traditional Chinese (Taiwan).

Pipeline per file:
  1. Split into segments: frontmatter / fenced code / inline code / prose.
     - fenced code & inline code are NEVER touched (code correctness > wording).
  2. Prose + frontmatter values: apply glossary zh-CN->zh-TW term map first,
     then OpenCC s2tw (chars) — s2twp phrases already covered by glossary for
     domain terms; s2twp is still used as base converter for common phrases.
  3. Write back only when changed; print per-file stats.
"""
import argparse, glob, os, re, sys

cc = None

# glossary from docs/99-admin/translation-glossary.md (zh-CN -> zh-TW)
GLOSSARY = {
    '接入点': '存取點',
    '监听模式': '監聽模式',
    '数据包注入': '封包注入',
    '网卡适配器': '無線網卡',
    '驱动程序': '驅動程式',
    '固件升级': '韌體更新',
    '固件更新': '韌體更新',
    '固件': '韌體',
    '故障排查': '疑難排解',
    '兼容性矩阵': '相容性矩陣',
    '快速入门': '快速入門',
    '无线网卡': 'Wi-Fi 無線網卡',
}
GLOSS_KEYS = sorted(GLOSSARY, key=len, reverse=True)

FENCE = re.compile(r'(```.*?```|~~~.*?~~~)', re.S)
INLINE = re.compile(r'(`[^`\n]+`)')
FM = re.compile(r'\A---\n(.*?)\n---\n', re.S)


def apply_glossary(t: str) -> str:
    for k in GLOSS_KEYS:
        t = t.replace(k, GLOSSARY[k])
    return t


def convert_segment(seg: str) -> str:
    out = []
    last = 0
    for m in INLINE.finditer(seg):
        out.append(cc.convert(apply_glossary(seg[last:m.start()])))
        out.append(m.group(0))          # inline code untouched
        last = m.end()
    out.append(cc.convert(apply_glossary(seg[last:])))
    return ''.join(out)


def convert_file(path: str, dry_run: bool = False):
    src = open(path, encoding='utf-8').read()
    parts, segs = [], []           # parts: ('text'|'fence', content)
    pos = 0
    for m in FENCE.finditer(src):
        if m.start() > pos:
            parts.append(('text', src[pos:m.start()]))
        parts.append(('fence', m.group(0)))
        pos = m.end()
    if pos < len(src):
        parts.append(('text', src[pos:]))

    changed_chars = 0
    for kind, content in parts:
        if kind == 'fence':
            continue
        new = convert_segment(content)
        if new != content:
            changed_chars += sum(1 for a, b in zip(content, new) if a != b) + abs(len(content) - len(new))
            content = new
        parts[parts.index((kind, content))] if False else None
    # rebuild
    out = []
    idx = 0
    # simpler: rebuild by replacing text parts sequentially
    res = src
    # redo properly (we mutated copies above); do it cleanly:
    pieces = []
    pos = 0
    for m in FENCE.finditer(src):
        pieces.append(convert_segment(src[pos:m.start()]))
        pieces.append(m.group(0))
        pos = m.end()
    pieces.append(convert_segment(src[pos:]))
    res = ''.join(pieces)
    if res != src and not dry_run:
        open(path, 'w', encoding='utf-8').write(res)
    return changed_chars


def main():
    parser = argparse.ArgumentParser(
        description='Convert zh-TW wiki Markdown files from Simplified/mixed Chinese to Traditional Chinese (Taiwan).'
    )
    parser.add_argument(
        '--root',
        help='Root directory containing zh-TW Markdown files (overrides ZHTW_ROOT env var).',
    )
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='List files that would change and per-file stats without writing any files.',
    )
    args = parser.parse_args()

    root = (args.root or '').strip() or (os.environ.get('ZHTW_ROOT') or '').strip()
    if not root:
        parser.error('a target folder is required via --root or ZHTW_ROOT')
    if not os.path.isdir(root):
        print(f'error: root directory does not exist: {root}', file=sys.stderr)
        sys.exit(2)

    files = sorted(glob.glob(os.path.join(glob.escape(root), '**', '*.md'), recursive=True))
    if not files:
        print(f'error: no .md files found under: {root}', file=sys.stderr)
        sys.exit(2)

    global cc
    from opencc import OpenCC
    cc = OpenCC('s2twp')

    total_files, total_delta = 0, 0
    for f in files:
        d = convert_file(f, dry_run=args.dry_run)
        if d:
            total_files += 1
            total_delta += d
            rel = os.path.relpath(f, root)
            print(f'{d:5d} {rel}')
    prefix = 'would_convert' if args.dry_run else 'converted'
    print(f'\n{prefix}={total_files}/{len(files)} files, approx_char_diff={total_delta}')


if __name__ == '__main__':
    main()
