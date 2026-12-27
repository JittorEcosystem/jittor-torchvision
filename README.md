# Jittor torchvision

[English](README.en.md) · [使用文档](docs/index.md)

为固定版本的 **torchvision** 提供 **Jittor + jittor-compat** 集成。安装并启用 Jittor 前端后，
在已注明的支持范围内继续使用官方 API；本仓维护集成边界与证据，不修改上游代码。

## 版本与状态

| 组件 | 配套版本 |
|---|---|
| torchvision | v0.29.2 / `42603011` |
| Jittor core | 2.0.0 / `891c51320fe9` |
| jittor-compat | 2.0.0 / `891c51320fe9` |
| 本 adapter | 2.0.0.dev1 （开发版） |

已通过 **121 项 host 测试**（pin 自洽、任务范围、运行 ID 唯一性、证据提交、设备与上游示例路径、上游快照、套件与官方测试记录的后端、测试选择与节点 ID、运行时来源、JUnit 报告与 pytest 结果判定）。
[打包检查](docs/testing.md)核对 sdist 和 wheel 中两项框架依赖的来源，并确认安装后的 wheel 能读取完整的 `compatibility.json`。
`support/tasks.json` 登记了 7 个**上游固定提交的官方示例**（路径见
[功能与芯片支持](docs/support.md)）。[验证记录](docs/validation.md)按套件和任务列出设备状态、torchvision 与 Jittor 提交和阻塞原因。
新任务记录须注明实际使用的设备数，旧记录缺少该字段时显示“未记录”。
五条 CUDA 通过记录缺少 Jittor 提交，仅作为历史结果保留。复验流程见[开发与维护](docs/development.md)。

## 开始使用

1. 按[安装与使用](docs/quickstart.md)建立独立 Jittor 环境并启用 compat。
2. [核对导入来源](docs/upstream-guide.md)后，在上游提交 `42603011` 的源码目录里运行官方示例。任务清单与链接见
   [功能与芯片支持](docs/support.md)。
3. 确认功能边界后，按[测速指南](docs/benchmarks.md)测量本库的常用任务。

## 文档

| 我要做什么 | 入口 |
|---|---|
| 安装并尝试运行 | [安装与使用](docs/quickstart.md) |
| 查询某功能、某芯片是否支持 | [功能与芯片支持](docs/support.md) |
| 查看选定配置与执行证据 | [验证记录](docs/validation.md) |
| 运行测试、查看当前验收 | [测试与验证](docs/testing.md) |
| 比较延迟与吞吐 | [测速](docs/benchmarks.md) |
| 升级适配或创建其他库的 adapter | [开发与维护](docs/development.md) |

## 仓库结构

```text
jittor_torchvision/    torchvision 专属适配代码与 pin
upstream/             固定版本的官方来源、示例清单、官方测试快照与选择
tests/                adapter 自身测试
examples/             本仓最小接入示例（任务指向上游官方示例）
support/              支持声明、任务表与当前证据
tools/                测试、支持页生成、打包检查
docs/                 面向使用者与维护者的文档
```

任务指向上游官方示例，本仓不复制示例代码；集成代码与测试留在本仓。
每个下游项目独立维护一个仓库；通用计算能力修回 Jittor，Torch 公共语义修回 compat。

[许可证](LICENSE.txt) · [官方 torchvision](https://github.com/pytorch/vision)
