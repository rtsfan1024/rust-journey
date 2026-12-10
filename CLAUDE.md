# Rust SDD 学习仓库 — 全局约定

项目架构与目录约定见 `.rust.md`；各章节具体需求、验收标准与允许依赖见对应子项目的 `pNNN-*/CLAUDE.md`。

## 1. 仓库与架构红线

- **多独立 Crate 隔离**：仓库刻意**不设根 `Cargo.toml`（非 Workspace）**。严禁在根目录创建 Workspace 或合并 `Cargo.lock` / `target/`。
- **基建配置冻结**：`.github/workflows/`、`.pre-commit-config.yaml`、`scripts/cargo_hook.py`、`deny.toml`、`rust-toolchain.toml`、`.gitattributes` 为冻结基建；编译或门禁报错时必须修复业务代码，严禁放宽 `[lints]` 或篡改门禁绕过检查。
- **Git 安全红线**：严禁使用 `git commit --no-verify` 或 `git push --no-verify`；未经我明确同意，不得自动执行 `git commit`、`git push` 或删除/注释已有测试。
- **新建子项目**：按 `pNNN-名称` 命名，复制 `p000-template` 修改 `Cargo.toml` 中的 `name`（保留 `publish = false` 与 `[lints]` 配置），并同步更新 CI 矩阵。

## 2. SDD 协作流与事实核查

- **契约先行（Spec-First）**：编写业务实现前，必须先给出核心 `struct`、`enum`、`trait` 定义与函数签名，经我确认后再生成实现代码。
- **依赖 API 核查**：引入或调用第三方 Crate 前，必须通过 GitHits MCP 检索 `Cargo.lock` 锁定版本的真实源码与文档，严禁编造方法或沿用过时的 Rust 2021 旧版写法。
- **最小依赖原则**：按当前章节需求引入最小依赖集合，严禁提前过度引入重型企业框架（未明确要求时，禁止擅自引入 `typed-builder`、`config`、`SmallVec`、`mockall` 等库）。

## 3. Rust 2024 编码红线

- **所有权与借用克制**：优先使用借用（`&T`、`&mut T`、`&str`、`&[T]`）；严禁为绕过借用检查器而堆砌 `.clone()` 或滥用 `Arc<Mutex<T>>`，确需克隆或共享可变状态时必须写注释说明理由。
- **错误处理分层**：生产代码严禁使用 `.unwrap()` / `.expect()`（单元测试除外），必须通过 `?` 或显式 `match` 处理；库层用 `thiserror` 定义领域错误枚举（含 `#[source]`），应用入口层用 `anyhow` 搭配 `.context()` / `.with_context()` 传播上下文。
- **类型驱动设计**：用 `enum` 表示状态机，尽量让非法状态在编译期不可表示；有默认空值的集合（`Vec`、`HashMap`、`HashSet`）不再外包 `Option`。
- **安全红线**：禁止 `unsafe` 代码块（含测试），确有必要须经确认并完整记录安全不变量；严禁在源码、日志或 `Debug` 输出中暴露凭据与敏感数据。
- **输出与日志边界**：CLI 程序的正常业务数据输出到 `stdout`（允许 `println!` / `BufWriter`），诊断日志用 `tracing` 输出到 `stderr`；严禁残留 `dbg!` 与 `todo!()`。

## 4. 构建、测试与门禁命令

- **执行路径隔离**：严禁在仓库根目录裸跑 `cargo`。必须先 `cd pNNN-<name>` 或传 `--manifest-path pNNN-<name>/Cargo.toml`。
- **本地自检命令（进入子项目目录后执行，与 CI 对齐）**：
  - `cargo fmt -- --check`
  - `cargo clippy --all-targets --all-features -- -D warnings`（规则统一维护在各项目 `Cargo.toml` 的 `[lints]`，不附加命令行覆盖参数）
  - `cargo nextest run --all-features --no-tests warn`
  - `cargo deny check`（增删依赖时执行）
- **双阶段本地钩子**：`pre-commit` 自动执行文件卫生、`typos` 与增量 `cargo fmt`；`pre-push` 自动按变更文件增量执行 `clippy`、`nextest` 与 `deny`。
- **测试规范**：单元测试放同文件 `#[cfg(test)] mod tests`，集成测试放 `tests/`；测试命名采用 `test_should_<预期行为>`；读取静态测试文件必须使用 `env!("CARGO_MANIFEST_DIR")` 拼接路径，不依赖当前工作目录。
- **提交规范**：中文 Conventional Commits，格式 `<type>: <简述>`（`feat`、`fix`、`docs`、`refactor`、`test`、`chore`）。

## 5. 按需参考手册（渐进式披露）

- 涉及 **Tokio 异步/Actor、网络 TLS、加密脱敏、复杂 `serde` 定制、结构化日志、性能剖析或属性测试** 时，先读取 `docs/rust-playbook.md` 遵循对应进阶选型规范；基础语法与轻量 CLI 项目无需加载。
