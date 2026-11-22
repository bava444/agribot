"""Checks that the AgriBot development environment is ready."""
import importlib
import shutil
import sys

def check(label, ok, hint=""):
    print(f"[{'OK' if ok else 'MISSING'}] {label}" + ("" if ok else f"  -> {hint}"))
    return ok

results = []
print("AgriBot environment check\n")

v = sys.version_info
results.append(check(f"Python {v.major}.{v.minor}.{v.micro}", v >= (3, 9), "use Python 3.9 or newer"))

for cmd, hint in [("git", "install Git"), ("mysql", "install MySQL and add it to PATH"),
                  ("mosquitto", "install Mosquitto and add it to PATH")]:
    results.append(check(f"{cmd} command available", shutil.which(cmd) is not None, hint))

for module, pkg in [("paho.mqtt.client", "paho-mqtt"), ("telegram", "python-telegram-bot"),
                    ("mysql.connector", "mysql-connector-python"), ("dotenv", "python-dotenv"),
                    ("pandas", "pandas"), ("numpy", "numpy"), ("matplotlib", "matplotlib"),
                    ("sklearn", "scikit-learn")]:
    try:
        importlib.import_module(module); ok = True
    except Exception:
        ok = False
    results.append(check(f"Python library: {pkg}", ok, f"pip install {pkg}"))

print(f"\n{sum(results)} of {len(results)} checks passed.")
if not all(results):
    print("Fix the MISSING items above and run this script again.")
