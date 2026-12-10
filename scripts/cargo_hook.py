#!/usr/bin/env python3
"""根据 pre-commit 传入的变更文件，自动路由到对应 Rust 子项目执行 cargo 检查。"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

COMMANDS: dict[str, list[str]] = {
    "fmt": ["cargo", "fmt", "--", "--check"],
    "clippy": ["cargo", "clippy", "--all-targets", "--all-features", "--", "-D", "warnings"],
    "test": ["cargo", "nextest", "run", "--all-features", "--no-tests", "warn"],
    # cargo-deny 从子项目目录向上自动发现根目录 deny.toml，无需 --config（跨版本稳定）
    "deny": ["cargo", "deny", "check"],
}


def find_crate_dir(rel_path: str) -> Path | None:
    p = (ROOT / rel_path).resolve()
    for parent in [p.parent, *p.parent.parents]:
        if parent == ROOT.parent:
            break
        if (parent / "Cargo.toml").is_file():
            return parent
    return None


def all_crate_dirs() -> list[Path]:
    return sorted(p.parent for p in ROOT.glob("*/Cargo.toml"))


def main() -> int:
    if len(sys.argv) < 3 or sys.argv[1] not in COMMANDS:
        print(f"用法: cargo_hook.py <{'|'.join(COMMANDS)}> <files...>", file=sys.stderr)
        return 2

    action = sys.argv[1]
    files = sys.argv[2:]

    # 若修改了根目录 deny.toml，则对所有子项目执行依赖审计
    if action == "deny" and any(Path(f).name == "deny.toml" for f in files):
        crates = all_crate_dirs()
    else:
        crates = sorted({d for f in files if (d := find_crate_dir(f)) is not None})

    for crate in crates:
        cmd = COMMANDS[action]
        print(f"==> [{crate.name}] {' '.join(cmd)}", flush=True)
        result = subprocess.run(cmd, cwd=crate)
        if result.returncode != 0:
            return result.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
