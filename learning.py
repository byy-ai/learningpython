import json
import os
import platform
import shutil
from datetime import datetime


def get_system_info():
    return {
        "os": platform.system(),
        "release": platform.release(),
        "version": platform.version(),
        "machine": platform.machine(),
        "hostname": platform.node(),
        "python_version": platform.python_version(),
    }


def check_disk_usage(path="."):
    total, used, free = shutil.disk_usage(path)
    return {
        "path": os.path.abspath(path),
        "total_gb": round(total / (1024 ** 3), 2),
        "used_gb": round(used / (1024 ** 3), 2),
        "free_gb": round(free / (1024 ** 3), 2),
        "percent_used": round((used / total) * 100, 2),
    }


def read_config(file_path="config.json"):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {"status": "config file not found", "file": file_path}
    except json.JSONDecodeError:
        return {"status": "invalid json format", "file": file_path}


def list_top_files(path=".", limit=5):
    entries = []
    try:
        for item in sorted(os.listdir(path), key=lambda x: os.path.getsize(os.path.join(path, x)), reverse=True)[:limit]:
            full_path = os.path.join(path, item)
            entries.append({
                "name": item,
                "size_bytes": os.path.getsize(full_path),
                "is_dir": os.path.isdir(full_path),
            })
    except FileNotFoundError:
        return []
    return entries


def main():
    print("Python for DevOps - Environment Check")
    print("=" * 40)

    system = get_system_info()
    print("System Information:")
    for key, value in system.items():
        print(f"- {key}: {value}")

    target_path = input("Enter a path to inspect (default: current directory): ").strip() or "."
    disk = check_disk_usage(target_path)
    print("\nDisk Usage:")
    for key, value in disk.items():
        print(f"- {key}: {value}")

    print("\nLargest files/folders:")
    for item in list_top_files(target_path):
        print(f"- {item['name']} | {item['size_bytes']} bytes | dir={item['is_dir']}")

    config = read_config("config.json")
    print("\nConfig Status:")
    print(json.dumps(config, indent=2))

    print(f"\nScript completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


if __name__ == "__main__":
    main()
