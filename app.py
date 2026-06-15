import os
import time
import sys

# FAIL=true 면 시작 직후 종료 (배포 실패 시뮬레이션)
if os.getenv("FAIL", "false").lower() == "true":
    print("ERROR: simulated startup failure", flush=True)
    sys.exit(1)

print("harness-demo started, running normally", flush=True)
while True:
    print("running...", flush=True)
    time.sleep(5)
