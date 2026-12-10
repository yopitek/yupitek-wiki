import importlib.util
import os
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "convert-zhtw.py"
HAS_OPENCC = importlib.util.find_spec("opencc") is not None
requires_opencc = pytest.mark.skipif(
    not HAS_OPENCC,
    reason="opencc is not installed in this environment",
)


def run_script(args, env_overrides=None, cwd=None):
    env = os.environ.copy()
    env.pop("ZHTW_ROOT", None)
    if env_overrides:
        for k, v in env_overrides.items():
            if v is None:
                env.pop(k, None)
            else:
                env[k] = v
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        env=env,
        cwd=cwd,
        capture_output=True,
        text=True,
    )


def test_missing_root_and_env_exits_2_without_modifying_files(tmp_path):
    sample = tmp_path / "doc.md"
    raw = "驱动程序与监听模式\n".encode("utf-8")
    sample.write_bytes(raw)

    proc = run_script([], cwd=tmp_path)

    assert proc.returncode == 2
    assert "usage" in proc.stderr.lower()
    assert sample.read_bytes() == raw


def test_empty_root_arg_and_empty_env_exit_2(tmp_path):
    proc_arg = run_script(["--root", ""], cwd=tmp_path)
    assert proc_arg.returncode == 2
    assert "usage" in proc_arg.stderr.lower()

    proc_env = run_script([], env_overrides={"ZHTW_ROOT": ""}, cwd=tmp_path)
    assert proc_env.returncode == 2
    assert "usage" in proc_env.stderr.lower()


def test_nonexistent_root_exits_2(tmp_path):
    missing = tmp_path / "does-not-exist"
    proc = run_script(["--root", str(missing)])

    assert proc.returncode == 2
    assert proc.stderr.strip() != ""


def test_empty_dir_without_md_files_exits_2(tmp_path):
    root = tmp_path / "no-md"
    root.mkdir()
    (root / "readme.txt").write_text("not markdown\n", encoding="utf-8")

    proc = run_script(["--root", str(root)])

    assert proc.returncode == 2
    assert ".md" in proc.stderr


@requires_opencc
def test_dry_run_lists_changed_file_without_writing(tmp_path):
    root = tmp_path / "docs"
    sub = root / "sub"
    sub.mkdir(parents=True)
    target = sub / "guide.md"
    raw = "请安装驱动程序并开启监听模式。\n".encode("utf-8")
    target.write_bytes(raw)

    proc = run_script(["--root", str(root), "--dry-run"])

    assert proc.returncode == 0, proc.stderr
    assert target.read_bytes() == raw
    assert os.path.join("sub", "guide.md") in proc.stdout


@requires_opencc
def test_normal_run_converts_glossary_and_preserves_code_fence(tmp_path):
    root = tmp_path / "docs"
    root.mkdir()
    target = root / "sample.md"
    fence = '```bash\n# 驱动程序 监听模式\necho "驱动程序"\n```'
    target.write_text(f"请安装驱动程序。\n\n{fence}\n", encoding="utf-8")

    proc = run_script(["--root", str(root)])

    assert proc.returncode == 0, proc.stderr
    assert "sample.md" in proc.stdout
    out = target.read_text(encoding="utf-8")
    assert "驅動程式" in out
    assert fence in out


@requires_opencc
def test_zhtw_root_env_var_works_and_cli_takes_precedence(tmp_path):
    env_root = tmp_path / "from-env"
    cli_root = tmp_path / "from-cli"
    env_root.mkdir()
    cli_root.mkdir()

    env_file = env_root / "a.md"
    cli_file = cli_root / "b.md"
    env_file.write_text("数据包注入\n", encoding="utf-8")
    cli_file.write_text("故障排查\n", encoding="utf-8")

    proc_env = run_script([], env_overrides={"ZHTW_ROOT": str(env_root)})
    assert proc_env.returncode == 0, proc_env.stderr
    assert "封包注入" in env_file.read_text(encoding="utf-8")
    assert cli_file.read_text(encoding="utf-8") == "故障排查\n"

    env_file.write_text("数据包注入\n", encoding="utf-8")
    proc_cli = run_script(
        ["--root", str(cli_root)],
        env_overrides={"ZHTW_ROOT": str(env_root)},
    )
    assert proc_cli.returncode == 0, proc_cli.stderr
    assert "疑難排解" in cli_file.read_text(encoding="utf-8")
    assert env_file.read_text(encoding="utf-8") == "数据包注入\n"
