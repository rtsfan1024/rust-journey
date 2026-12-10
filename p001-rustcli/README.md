# p001-rustcli — CLI 工具开发

Rust 学习仓库的第 2 个项目：开发一个命令行（CLI）工具，练习 Rust 应用开发。

## 项目内容

- **练习素材**: [assets/juventus.csv](assets/juventus.csv) — 尤文图斯俱乐部一线队阵容数据（来源 [The-Football-Data](https://github.com/buckthorndev/The-Football-Data)），字段包括姓名、位置、出生日期、国籍、球衣号码
- **当前状态**: 🚧 骨架阶段 — `src/main.rs` 仅输出 Hello World，尚未引入外部依赖，CLI 功能开发中
- **工程配置**: Rust 2024 edition；lint 采用 `Cargo.toml` 声明式 `[lints]` 表（clippy `all` = deny、`pedantic` = warn，另豁免少量学习项）；工具链由根目录 `rust-toolchain.toml` 统一为 stable

## 学习目标

围绕 CLI 应用开发（详见 [CLAUDE.md](CLAUDE.md)）：

1. **命令行参数解析** — 子命令、选项与位置参数的定义和校验
2. **文件 I/O** — 读取并解析 CSV 数据，实现查询与统计
3. **错误处理** — 应用代码用 `anyhow` + `.context()` 传播错误，禁止 `unwrap()`
4. **外部 crate 使用** — 依赖选型（如 `clap`、`serde`）与版本管理

## 运行方式

```bash
# 骨架阶段：输出 Hello World
cargo run

# 引入参数解析后：用 -- 向程序传递 CLI 参数
cargo run -- [参数]
```

## 开发命令

```bash
cargo build                                # 构建
cargo test                                 # 测试
cargo fmt                                  # 格式化（stable，与 CI 一致）
cargo clippy --all-targets -- -D warnings  # 静态检查（警告视为错误）
```

## 相关文档

- 项目约定：[CLAUDE.md](CLAUDE.md)（本目录）与根 [CLAUDE.md](../CLAUDE.md)（全局规范）
- 仓库结构与新建项目流程：[../README.md](../README.md)、[../.rust.md](../.rust.md)
