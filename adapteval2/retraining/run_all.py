# -*- coding: utf-8 -*-
"""Runs all 80 models (4 arms x 4 models x 5 seeds). Finished runs are skipped, so it can be restarted."""
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "training"))
from run_all_v2 import ATTEMPTS, MODELS, SEEDS, wait_for_memory  # noqa: E402

ARMS = ["base", "ordinary", "negation", "codemix"]
MIN_FREE_GPU_MB = 2800


def gpu_free():
    return int(subprocess.check_output(["nvidia-smi", "--query-gpu=memory.free", "--format=csv,noheader,nounits"]).split()[0])


def wait_for_gpu():
    if gpu_free() < MIN_FREE_GPU_MB:
        print(time.strftime("%H:%M"), "WAITING for the GPU:", gpu_free(), "MB free", flush=True)
        while gpu_free() < MIN_FREE_GPU_MB:
            time.sleep(30)


os.makedirs(os.path.join(HERE, "logs"), exist_ok=True)
todo = [(s, m, a) for s in SEEDS for m in MODELS for a in ARMS]
for i, (seed, m, arm) in enumerate(todo, 1):
    out = os.path.join(HERE, "results", arm, f"{m}_seed{seed}.json")
    if os.path.exists(out):
        continue
    for attempt in range(1, ATTEMPTS + 1):
        wait_for_gpu()
        wait_for_memory()
        t = time.time()
        with open(os.path.join(HERE, "logs", f"{arm}_{m}_{seed}.log"), "w", encoding="utf-8") as f:
            code = subprocess.call([sys.executable, "-X", "utf8", os.path.join(HERE, "train.py"), "--model", m, "--arm", arm,
                                    "--seed", str(seed)], stdout=f, stderr=subprocess.STDOUT)
        if code == 0 and os.path.exists(out):
            break
        print(f"FAILED {arm} {m} {seed} (exit {code}, attempt {attempt})", flush=True)
        time.sleep(60)
    else:
        sys.exit(1)
    print(time.strftime("%H:%M"), f"{i}/80 {arm} {m} {seed} done in {(time.time() - t) / 60:.1f} min", flush=True)
print("ALL DONE", flush=True)
