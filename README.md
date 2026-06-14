# ai-tech-support-skill

## Project Overview

`ai-tech-support-skill` is an AI-assisted troubleshooting knowledge base Skill for IT support, desktop support, basic Linux operations, and network diagnostics.

## 项目介绍

`ai-tech-support-skill` 是一个面向 IT 技术支持、桌面运维、Linux 基础运维、网络排障和基础实施运维场景的 Codex/Agent Skill 项目。

项目核心目标不是自动修复故障，而是把常见技术问题整理成适合 AI 引用的排查知识结构，让 AI 能先帮用户做问题归类、信息补充和基础排查方向建议。

本项目由个人主导完成需求定义、场景拆分、知识整理、脚本设计和测试验收，Codex/AI 作为辅助开发工具参与内容组织与代码实现。

第一版优先保证：

- 项目结构清晰
- 内容适合初学者理解
- 能在本地命令行运行
- 适合放到 GitHub 展示
- 适合在面试中讲解思路

## 适用场景

本项目当前覆盖以下常见场景：

- Windows 系统异常排查
- 打印机连接失败排查
- 网络连通性排查
- Linux 服务启动失败排查
- Nginx 访问异常排查
- PXE 无人值守安装失败排查

适合的使用人群：

- 编程小白
- IT 技术支持初级岗位
- 桌面运维初级岗位
- Linux 基础运维初级岗位
- IDC / 实施运维初级岗位

## 项目结构

```text
ai-tech-support-skill/
├── .agents/
│   └── skills/
│       └── it-troubleshooting/
│           ├── SKILL.md
│           ├── references/
│           │   ├── linux-service-startup.md
│           │   ├── network-connectivity.md
│           │   ├── nginx-access.md
│           │   ├── printer-connection.md
│           │   ├── pxe-unattended-install.md
│           │   └── windows-system.md
│           └── scripts/
│               └── simple_fault_helper.py
├── examples/
│   ├── network-connectivity-case.md
│   ├── nginx-access-case.md
│   └── pxe-unattended-install-case.md
├── AGENTS.md
├── README.md
└── .gitignore
```

各目录说明：

- `.agents/skills/it-troubleshooting/SKILL.md`：Skill 的核心规则和输出结构
- `references/`：六类故障的详细排查参考文档
- `scripts/simple_fault_helper.py`：本地命令行辅助脚本
- `examples/`：适合 GitHub 展示和面试讲解的示例案例
- `AGENTS.md`：项目维护规则和约束

## 如何运行脚本

前提：

- 已安装 Python 3
- 当前终端可使用 `py` 或 `python`

在项目根目录运行：

```powershell
py .agents/skills/it-troubleshooting/scripts/simple_fault_helper.py network
```

如果你的环境没有 `py`，也可以运行：

```powershell
python .agents/skills/it-troubleshooting/scripts/simple_fault_helper.py network
```

脚本特点：

- 只输出排查建议
- 不自动执行系统命令
- 不修改配置
- 不联网
- 不依赖第三方库

## 支持的故障类型

当前脚本支持以下关键词分类：

- `windows / 系统 / 蓝屏 / 卡顿`
- `printer / 打印机`
- `network / 网络 / ping / dns`
- `linux / service / systemctl / 服务`
- `nginx / 403 / 404 / 502`
- `pxe / kickstart / tftp / dhcp`

运行示例：

```powershell
py .agents/skills/it-troubleshooting/scripts/simple_fault_helper.py nginx
```

无效关键词示例：

```powershell
py .agents/skills/it-troubleshooting/scripts/simple_fault_helper.py unknown
```

## 示例案例

项目目前提供 3 个示例文件：

- `examples/network-connectivity-case.md`
  说明 Wi-Fi 已连接但网页打不开、`ping` 网关正常、`ping` 域名失败的排查思路
- `examples/nginx-access-case.md`
  说明访问网站返回 `502 Bad Gateway` 时的基础排查方向
- `examples/pxe-unattended-install-case.md`
  说明 PXE 启动时报 `could not find kernel image: vmlinuz` 或无法获取启动文件时的排查思路

这些示例适合：

- GitHub 项目展示
- 面试时讲解问题归类方式
- 演示 Skill 如何把自然语言问题转成结构化排查建议

## 项目原则

- 不开发 Web 页面
- 不连接外部 API
- 不使用数据库
- 不引入复杂依赖
- 不自动执行高风险系统操作
- 输出内容优先适合初学者阅读
- 所有高风险操作必须提示人工复核

## 后续计划

后续可以继续补充但当前未包含的内容：

- 完善 README 中的更多运行截图或命令示例
- 增加更多 examples 示例文件
- 扩展脚本的关键词识别和输出格式
- 增加更完整的故障分类说明
- 补充更完善的安装、使用和贡献说明

第一版暂不包含：

- Web 页面
- 数据库
- 登录系统
- 云部署
- 外部 API 集成

## 免责声明

本项目提供的 AI 输出、知识文档和脚本结果仅用于辅助分析，不能替代专业技术人员的最终判断。

涉及以下操作时，必须先人工复核：

- 重启服务或设备
- 修改系统、网络或安全配置
- 安装、卸载或更新驱动和软件
- 删除文件或清理数据
- 调整权限、防火墙、代理、VPN、DHCP、TFTP、Nginx、Kickstart 等配置

在真实环境中操作前，应先确认影响范围、备份重要数据，并准备回退方案。
