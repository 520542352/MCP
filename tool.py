import platform
import psutil
import subprocess
import json

def get_host_info() -> str:
    """get host information
    Returns:
        str: the host information in JSON string
    """
    info: dict[str, str] = {
        "system": platform.system(),
        "release": platform.release(),
        "machine": platform.machine(),
        "processor": platform.processor(),
        "memory_gb": str(round(psutil.virtual_memory().total/(1024**3), 2)),
    }
    cpu_count: int | None = psutil.cpu_count(logical=True)
    info["cpu_count"] = str(cpu_count) if cpu_count is not None else "-1"

    try:
        system = platform.system()
        cpu_model = "Unknown"

        if system == "Windows":
            # 【Windows 稳定版】不依赖 split 解析，避免报错
            result = subprocess.check_output(
                ["wmic", "cpu", "get", "name"],
                encoding="gbk",
                errors="ignore"
            )
            lines = [l.strip() for l in result.splitlines() if l.strip() and "Name" not in l]
            if lines:
                cpu_model = lines[0]

        elif system == "Darwin":
            cpu_model = subprocess.check_output(
                ["sysctl", "-n", "machdep.cpu.brand_string"]
            ).decode().strip()

        elif system == "Linux":
            result = subprocess.check_output(
                ["cat", "/proc/cpuinfo"],
                encoding="utf-8",
                errors="ignore"
            )
            for line in result.splitlines():
                if "model name" in line:
                    cpu_model = line.split(":", 1)[1].strip()
                    break

        info["cpu_model"] = cpu_model

    except Exception:
        # 实在失败，用 psutil 兜底（Windows 必生效）
        try:
            info["cpu_model"] = platform.processor()
        except:
            info["cpu_model"] = "Unknown"

    return json.dumps(info, indent=4)

if __name__ == '__main__':
    print(get_host_info())