# PXE 无人值守安装失败排查

## 目录

- [适用场景](#适用场景)
- [常见现象](#常见现象)
- [需要收集的信息](#需要收集的信息)
- [低风险排查步骤](#低风险排查步骤)
- [常用命令](#常用命令)
- [结果判断](#结果判断)
- [需要人工复核的操作](#需要人工复核的操作)
- [升级建议](#升级建议)

## 适用场景

本文档用于排查基础 PXE 网络启动和 Kickstart 无人值守安装失败，适合 Linux 基础运维、IDC 运维和实施运维初级岗位参考。

典型启动链路为：

```text
客户端网卡启动
→ DHCP 分配地址并提供启动服务器信息
→ TFTP 下载启动文件
→ 加载 pxelinux.0、vmlinuz 和 initrd.img
→ 访问 FTP 或 HTTP 安装源
→ 读取 Kickstart 配置
→ 开始自动安装
```

本文档中的命令只用于人工查看和收集信息，不应由 AI 自动执行。PXE 配置错误可能影响同一网络中的多台设备，修改 DHCP、TFTP、启动文件或安装配置前必须人工复核。

## 常见现象

- 客户端没有出现网络启动选项
- 客户端未获得 IP 地址
- 提示 `PXE-E51`、`PXE-E53` 或找不到启动文件
- 客户端获得 IP 后一直等待或超时
- 无法下载 `pxelinux.0`
- 可以下载启动文件，但无法加载 `vmlinuz` 或 `initrd.img`
- 启动后进入安装界面，但找不到 FTP 或 HTTP 安装源
- Kickstart 文件无法下载或无法解析
- 安装过程停在网络、磁盘分区或软件包阶段
- 同一批设备中只有部分设备可以 PXE 启动
- Legacy BIOS 客户端可以启动，但 UEFI 客户端失败

## 需要收集的信息

排查前尽量确认以下信息：

- 客户端品牌、型号和网卡信息
- 客户端使用 Legacy BIOS 还是 UEFI
- 客户端屏幕上的完整错误代码
- 客户端是否获得 IP 地址
- DHCP、TFTP 和 FTP/HTTP 服务是否在同一台服务器
- PXE 服务器的 Linux 发行版和版本
- DHCP、TFTP、Web 或 FTP 服务名称
- TFTP 根目录
- 使用的启动文件名称
- `pxelinux.0`、`vmlinuz`、`initrd.img` 和 Kickstart 文件路径
- 安装源和 Kickstart URL
- 故障影响一台客户端，还是所有客户端
- 最近是否修改 DHCP、镜像、启动菜单、Kickstart 或网络配置
- 用户已经尝试过的操作及结果

分享配置和日志前，应隐藏密码、令牌、内部地址、主机名、资产编号和其他敏感信息。

## 低风险排查步骤

### 1. 确认客户端启动模式和启动顺序

- 进入客户端 BIOS 或 UEFI 设置界面。
- 确认网卡启动功能已经启用。
- 确认网络启动位于本次启动顺序中。
- 确认客户端使用 Legacy BIOS 还是 UEFI。
- 如果设备支持一次性启动菜单，记录是否可以看到网卡启动项。

结果判断：

- 看不到网络启动项时，可能是网卡启动未启用、网卡不支持或固件设置不正确。
- `pxelinux.0` 通常用于 Legacy BIOS 客户端。
- UEFI 客户端通常需要 EFI 启动文件，例如 `grubx64.efi` 或 `shimx64.efi`，不能直接假设与 Legacy BIOS 使用相同文件。
- 修改 BIOS、UEFI、Secure Boot 或启动顺序前需要人工确认。

### 2. 确认客户端物理网络

- 检查客户端网线、交换机端口和网口指示灯。
- 确认客户端连接到提供 PXE 服务的正确网络。
- 使用同一网线或交换机端口测试其他已知正常设备。

结果判断：

- 网口无指示灯时，优先检查线缆、网卡和交换机端口。
- 只有一个端口或一台客户端失败时，可能是客户端硬件或接入端口问题。
- 多台客户端同时失败时，可能是 DHCP、TFTP、网络或 PXE 服务器问题。

### 3. 检查 DHCP 服务状态

不同发行版的服务名称可能不同，可以根据实际环境人工查看：

```bash
systemctl status dhcpd --no-pager
systemctl status isc-dhcp-server --no-pager
```

查看 DHCP 端口：

```bash
ss -lunp
```

重点确认 DHCP 配置是否提供：

- 可分配的 IP 地址范围
- 默认网关和子网掩码
- PXE 启动服务器地址，常见为 `next-server`
- 客户端需要下载的启动文件，常见为 `filename`

结果判断：

- 客户端没有获得 IP，优先检查 DHCP 服务、地址池、网络范围和中继。
- 客户端获得 IP 但没有启动服务器信息，可能是 PXE 相关 DHCP 选项缺失。
- `filename` 与客户端启动模式不匹配时，可能出现找不到启动文件。
- 同一网络存在多个 DHCP 服务器时，客户端可能收到错误响应，需要升级给网络管理员。

### 4. 检查 TFTP 服务和 UDP 69 端口

根据实际环境人工查看 TFTP 服务：

```bash
systemctl status tftp --no-pager
systemctl status tftpd-hpa --no-pager
```

查看 UDP 监听：

```bash
ss -lunp
```

结果判断：

- DHCP 正常但下载启动文件超时，优先检查 TFTP 服务、UDP 69、TFTP 根目录和网络访问。
- TFTP 服务名称可能因发行版不同而变化。
- TFTP 可能由 Socket 激活，不能只根据一个服务名称判断是否正常。
- 不要直接关闭防火墙来测试。

### 5. 检查启动文件

在实际 TFTP 根目录中人工确认以下文件：

```text
pxelinux.0
vmlinuz
initrd.img
```

查看文件是否存在及权限：

```bash
ls -l <TFTP根目录>
ls -l <pxelinux.0路径>
ls -l <vmlinuz路径>
ls -l <initrd.img路径>
```

结果判断：

- `pxelinux.0` 不存在或路径与 DHCP 的 `filename` 不一致时，客户端无法下载启动程序。
- `vmlinuz` 或 `initrd.img` 路径与启动菜单不一致时，客户端会在后续加载阶段失败。
- 文件大小为零或复制不完整时，需要重新确认镜像来源。
- 文件存在不代表 TFTP 一定可以读取，还要结合服务根目录、权限和日志判断。

### 6. 检查启动菜单和路径

Legacy BIOS 的 PXELINUX 配置常见于：

```text
pxelinux.cfg/default
```

人工查看配置中：

- `KERNEL` 指向的 `vmlinuz` 路径
- `APPEND` 中的 `initrd` 路径
- 安装源参数
- Kickstart 参数和 URL

结果判断：

- 路径通常相对于 TFTP 根目录，应与实际文件位置一致。
- 文件名大小写不一致可能导致 Linux 服务端找不到文件。
- 启动参数拼写错误可能导致内核加载后无法找到安装源或 Kickstart 文件。
- 不要在未备份时直接修改启动菜单。

### 7. 检查 FTP 或 HTTP 安装源

查看服务状态时，应根据实际环境选择正确服务名称：

```bash
systemctl status httpd --no-pager
systemctl status apache2 --no-pager
systemctl status nginx --no-pager
systemctl status vsftpd --no-pager
```

从授权的测试设备检查 HTTP 地址：

```bash
curl -I http://<服务器地址>/<安装源路径>/
```

结果判断：

- HTTP 返回成功或重定向响应，说明 Web 服务能够响应，但不代表安装源内容完整。
- 返回 `403` 时，可能是目录权限或 Web 配置问题。
- 返回 `404` 时，可能是 URL 或目录路径错误。
- 连接超时或拒绝时，检查服务状态、监听端口、网络和防火墙。
- FTP 安装源应结合 FTP 服务日志和授权测试判断，不要匿名暴露敏感目录。

### 8. 检查 Kickstart 配置

确认启动参数中的 Kickstart 地址与实际文件一致，例如：

```text
inst.ks=http://<服务器地址>/<Kickstart文件路径>
```

旧版本发行版可能使用不同参数，应以目标系统安装文档为准。

人工检查：

- Kickstart 文件是否存在
- URL 是否可以从客户端网络访问
- 文件是否包含正确的安装源
- 网络、磁盘分区和软件包配置是否适合目标设备
- 文件中是否包含明文密码、密钥或其他敏感信息

结果判断：

- Kickstart URL 返回 `404`，通常是路径或文件名错误。
- 文件可以下载但安装器提示解析错误，可能是语法或版本兼容问题。
- 安装停在磁盘分区阶段时，可能是磁盘名称、分区规则或存储设备差异。
- 不要直接在真实设备上反复测试可能清空磁盘的配置。

### 9. 查看相关日志

根据实际服务名称查看近期日志：

```bash
journalctl -u <DHCP服务名称> -n 50 --no-pager
journalctl -u <TFTP服务名称> -n 50 --no-pager
journalctl -u <HTTP或FTP服务名称> -n 50 --no-pager
```

结果判断：

- DHCP 日志中没有客户端请求时，可能是客户端、网络、VLAN 或中继问题。
- TFTP 日志出现 `file not found` 时，检查根目录、文件名和 DHCP `filename`。
- TFTP 日志出现 `permission denied` 时，检查文件权限、服务用户和安全策略。
- Web 或 FTP 日志出现 `404` 时，检查安装源和 Kickstart URL。

### 10. 按启动阶段定位问题

按照客户端最后成功的阶段判断：

1. 看不到网络启动项：检查客户端固件和网卡。
2. 无法获得 IP：检查 DHCP 和网络。
3. 获得 IP 但找不到启动文件：检查 DHCP `next-server`、`filename` 和 TFTP。
4. 下载 `pxelinux.0` 后失败：检查启动菜单、`vmlinuz` 和 `initrd.img`。
5. 进入安装器后找不到源：检查 FTP/HTTP 服务和安装源路径。
6. 找不到 Kickstart：检查 Kickstart URL、文件和网络。
7. 自动安装中断：检查 Kickstart 内容、硬件差异和安装日志。

## 常用命令

以下命令只用于人工查看和验证：

```bash
ip address
ip route
ss -lunp
ss -lntp
systemctl status <服务名称> --no-pager
journalctl -u <服务名称> -n 50 --no-pager
ls -l <文件或目录路径>
curl -I http://<服务器地址>/<路径>
```

根据环境可能使用：

```bash
systemctl status dhcpd --no-pager
systemctl status isc-dhcp-server --no-pager
systemctl status tftp --no-pager
systemctl status tftpd-hpa --no-pager
systemctl status httpd --no-pager
systemctl status apache2 --no-pager
systemctl status nginx --no-pager
systemctl status vsftpd --no-pager
```

说明：

- `ip address` 和 `ip route` 查看服务器网络配置。
- `ss -lunp` 查看 UDP 服务，例如 DHCP 和 TFTP。
- `ss -lntp` 查看 HTTP、HTTPS 或 FTP 等 TCP 监听。
- `journalctl` 查看对应服务的近期日志。
- `curl -I` 只检查 HTTP 响应头，不验证完整安装内容。
- 命令出现权限不足时，先记录错误，不要立即提升权限。

## 结果判断

可以按照以下顺序缩小范围：

1. 客户端是否启用正确的网卡启动模式和启动顺序。
2. 客户端物理网络是否正常。
3. DHCP 是否分配 IP 并提供正确的启动服务器和文件名。
4. TFTP 是否运行并提供正确的启动文件。
5. `pxelinux.0`、`vmlinuz` 和 `initrd.img` 是否存在且路径匹配。
6. Legacy BIOS 和 UEFI 客户端是否使用了匹配的启动文件。
7. FTP 或 HTTP 安装源是否可以从客户端网络访问。
8. Kickstart URL、语法和安装源是否正确。
9. 日志中客户端最后成功和首次失败的阶段是什么。

不要同时修改多个环节。一次只验证启动链中的一个阶段，否则难以确认哪项改动真正解决了问题。

## 需要人工复核的操作

以下操作可能影响多台客户端、网络服务或目标磁盘，执行前必须人工复核：

- 修改 DHCP 地址池、`next-server`、`filename` 或 PXE 选项
- 启动、停止、重启或重新加载 DHCP、TFTP、FTP、HTTP 服务
- 修改 TFTP 根目录、启动菜单或启动文件
- 替换 `pxelinux.0`、`vmlinuz`、`initrd.img` 或系统镜像
- 修改 FTP/HTTP 安装源、目录权限或访问控制
- 修改 Kickstart 网络、分区、软件包、用户或安装后脚本
- 修改防火墙、SELinux、AppArmor、VLAN、DHCP Relay 或交换机配置
- 修改客户端 BIOS、UEFI、Secure Boot 或启动顺序
- 在真实设备上启动可能擦除磁盘的无人值守安装

不能由 AI 自动执行服务重启、配置修改、权限修改、文件替换或无人值守安装。

复核时确认：

- 当前网络中是否已经存在 DHCP 服务
- 操作是否会影响其他客户端
- 配置和启动文件是否已经备份
- Legacy BIOS 与 UEFI 是否需要不同配置
- 安装目标是否为授权测试设备
- Kickstart 是否会自动清空或重新分区磁盘
- 是否有明确的停止条件和回退方法
- 是否符合组织的网络和变更流程

## 升级建议

出现以下情况时，整理证据并升级给 Linux、网络、IDC 或实施负责人：

- 同一网络中可能存在多个 DHCP 服务器
- 需要修改 VLAN、DHCP Relay、交换机或防火墙配置
- UEFI、Secure Boot 或特殊网卡兼容性无法确认
- TFTP 请求到达但文件持续无法下载
- 安装源包含损坏或不完整的软件包
- Kickstart 涉及复杂磁盘阵列、加密、特殊存储或安装后脚本
- 无人值守配置可能误删真实设备数据
- 多台客户端或批量部署同时失败
- 完成低风险检查后仍无法确定原因

升级时提供客户端型号和启动模式、完整 PXE 错误、客户端获得的 IP、DHCP 选项摘要、TFTP 根目录、启动文件路径、安装源 URL、Kickstart URL、脱敏日志、故障阶段和已经尝试过的步骤。
