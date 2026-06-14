import sys


TOPICS = [
    {
        "name": "Windows 系统异常",
        "reference": ".agents/skills/it-troubleshooting/references/windows-system.md",
        "keywords": ["windows", "系统", "蓝屏", "卡顿"],
        "steps": [
            "先确认问题影响的是单个软件还是整个系统。",
            "查看最近是否安装过更新、驱动或新软件。",
            "查看任务管理器中的 CPU、内存、磁盘占用。",
            "记录错误信息、蓝屏代码或异常现象出现的时间。",
        ],
    },
    {
        "name": "打印机连接失败",
        "reference": ".agents/skills/it-troubleshooting/references/printer-connection.md",
        "keywords": ["printer", "打印机"],
        "steps": [
            "先检查打印机本体是否开机、是否有卡纸或缺纸告警。",
            "确认当前电脑是 USB 连接、网络连接还是共享打印机。",
            "查看 Windows 中打印机状态和打印队列是否异常。",
            "记录驱动状态、打印服务状态和错误提示。",
        ],
    },
    {
        "name": "网络连通性问题",
        "reference": ".agents/skills/it-troubleshooting/references/network-connectivity.md",
        "keywords": ["network", "网络", "ping", "dns"],
        "steps": [
            "先确认是只有当前设备异常，还是同网络中的多台设备都异常。",
            "查看本机 IP、网关、DNS 是否正常。",
            "按顺序检查网关、目标 IP 和目标域名的连通性。",
            "记录代理、VPN 和最近的网络变更情况。",
        ],
    },
    {
        "name": "Linux 服务启动失败",
        "reference": ".agents/skills/it-troubleshooting/references/linux-service-startup.md",
        "keywords": ["linux", "service", "systemctl", "服务"],
        "steps": [
            "先确认服务名称是否正确，软件是否已经安装。",
            "查看 systemctl status 的状态、结果和最后几行错误。",
            "检查配置文件、日志、端口占用和权限问题。",
            "确认依赖服务是否正常，例如数据库、网络或挂载点。",
        ],
    },
    {
        "name": "Nginx 访问异常",
        "reference": ".agents/skills/it-troubleshooting/references/nginx-access.md",
        "keywords": ["nginx", "403", "404", "502"],
        "steps": [
            "先确认访问使用的域名、协议和端口是否正确。",
            "查看 Nginx 服务状态和配置检查结果。",
            "检查监听端口、本机访问结果以及访问日志和错误日志。",
            "根据 403、404、502 等状态码继续缩小范围。",
        ],
    },
    {
        "name": "PXE 无人值守安装失败",
        "reference": ".agents/skills/it-troubleshooting/references/pxe-unattended-install.md",
        "keywords": ["pxe", "kickstart", "tftp", "dhcp"],
        "steps": [
            "先确认客户端启动顺序、启动模式和物理网络连接。",
            "检查 DHCP 是否分配地址并提供正确的启动文件信息。",
            "检查 TFTP 是否能提供 pxelinux.0、vmlinuz 和 initrd.img。",
            "确认安装源和 Kickstart 地址是否可访问且路径正确。",
        ],
    },
]


def find_topic(user_input):
    normalized = user_input.strip().lower()
    if not normalized:
        return None

    # Keyword matching is substring-based so simple mixed input like
    # "nginx 502" or "windows 蓝屏" can be recognized without extra parsing.
    for topic in TOPICS:
        for keyword in topic["keywords"]:
            if keyword in normalized:
                return topic
    return None


def print_supported_types():
    print("未识别的故障类型。")
    print("支持的关键词示例：")
    print("  windows / 系统 / 蓝屏 / 卡顿")
    print("  printer / 打印机")
    print("  network / 网络 / ping / dns")
    print("  linux / service / systemctl / 服务")
    print("  nginx / 403 / 404 / 502")
    print("  pxe / kickstart / tftp / dhcp")


def print_topic(topic):
    print(f"问题类型：{topic['name']}")
    print(f"建议查看的参考文档：{topic['reference']}")
    print("基础排查步骤：")
    for index, step in enumerate(topic["steps"], start=1):
        print(f"{index}. {step}")
    print("人工复核提醒：")
    print("涉及重启服务、修改配置、调整权限、安装驱动、修改网络或清理数据时，必须先由人工确认影响范围和回退方法。")
    print("本脚本只输出排查建议，不会执行系统命令、修改配置或联网。")


def main():
    if len(sys.argv) < 2:
        print("用法：py .agents/skills/it-troubleshooting/scripts/simple_fault_helper.py <故障关键词>")
        print_supported_types()
        return 1

    user_input = " ".join(sys.argv[1:])
    topic = find_topic(user_input)
    if topic is None:
        print_supported_types()
        return 1

    print_topic(topic)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
