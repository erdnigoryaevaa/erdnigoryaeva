"""Последовательно запускает семь заданий."""

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent

if __name__ == "__main__":
    for filename in ("field", "gen_random", "unique", "sort", "print_result", "cm_timer", "process_data"):
        print(f"\n=== {filename}.py ===", flush=True)
        command = [sys.executable, "-m", f"lab_python_fp.{filename}"]
        if filename == "process_data" and not (ROOT / "lab_python_fp/data_light.json").exists():
            print("Демонстрационные данные demo_data.json", flush=True)
            command.append("lab_python_fp/demo_data.json")
        if filename != "process_data":
            subprocess.run(command, cwd=ROOT, check=True)
            continue
        result = subprocess.run(command, cwd=ROOT, check=True, text=True, capture_output=True)
        print("Первые пять строк каждого этапа. Полный вывод доступен в process_data.py.")
        shown = 0
        for line in result.stdout.splitlines():
            if line in ("f1", "f2", "f3", "f4"):
                shown = 0
                print(line)
            elif line.startswith("time:") or shown < 5:
                shown += 1
                print(line)
            elif shown == 5:
                shown += 1
                print("…")
