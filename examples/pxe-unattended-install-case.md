# 示例：PXE 启动时报找不到 vmlinuz

## 用户输入的故障描述

服务器通过 PXE 启动时，屏幕提示 `could not find kernel image: vmlinuz`。  
有时候也会卡在获取启动文件的阶段，进不了安装界面。

## AI/Skill 应该如何归类问题

这个问题应归类为：`PXE 无人值守安装失败`

重点方向：

- DHCP 可能已经部分工作
- TFTP 启动链路或启动菜单路径可能有问题
- `vmlinuz`、`initrd.img` 或 `pxelinux.0` 的路径、文件名或根目录配置可能不一致

## 需要补充的信息

- 客户端是 Legacy BIOS 还是 UEFI
- 客户端是否已经获得 IP 地址
- DHCP 提供的启动文件名是什么
- TFTP 根目录是什么
- `vmlinuz`、`initrd.img` 和 `pxelinux.0` 实际放在哪个目录
- 最近是否替换过镜像、启动菜单或 Kickstart 配置
- 故障影响单台客户端还是多台客户端

## 基础排查步骤

1. 先确认客户端启动顺序和启动模式是否正确。
2. 检查客户端是否已经从 DHCP 获得 IP 和正确的启动文件信息。
3. 检查 TFTP 服务是否正常，以及 `pxelinux.0` 是否能被正确提供。
4. 查看启动菜单配置，确认 `vmlinuz` 和 `initrd.img` 路径与实际文件位置一致。
5. 如果进入安装器后仍失败，再继续检查安装源和 Kickstart 地址。

## 建议查看的参考文档

- `.agents/skills/it-troubleshooting/references/pxe-unattended-install.md`

## 人工复核提醒

如果后续需要修改 DHCP 选项、替换启动文件、调整 TFTP 根目录、修改 Kickstart 或变更客户端启动模式，必须先人工确认影响范围。  
PXE 改动可能影响同一网络中的多台设备，本项目中的 AI 和脚本不能自动执行这些操作。

## 升级建议

如果确认：

- 多台客户端都出现相同错误
- DHCP、TFTP 或安装源服务本身异常
- UEFI 和 Legacy BIOS 启动文件不匹配
- 需要修改网络设备、DHCP Relay、VLAN 或 Kickstart 分区配置

则应整理客户端错误信息、DHCP 选项、启动文件路径和服务日志，升级给 Linux、网络或实施负责人处理。
