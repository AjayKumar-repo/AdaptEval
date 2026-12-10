# -*- coding: utf-8 -*-
"""
Runs the whole v2 experiment. Finished runs are skipped, so it can be restarted.

    python training/run_all_v2.py

1. Tuning: each model at each learning rate in LRS, seed 42, validation data only.
2. Final: the learning rate with the lowest validation loss, for every seed.
"""

import ctypes
import json
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS = ["muril", "xlmr", "mbert", "indicbert"]
LRS = [2e-5, 5e-5]
SEEDS = [42, 43, 44, 45, 46]
MIN_FREE_GB = 5.0  # a run peaks at about 3.5 GB of Windows virtual memory
ATTEMPTS = 6


def free_virtual_gb():
    if os.name != "nt":  # the check only matters on Windows, which caps committed memory
        return float("inf")
    class Status(ctypes.Structure):
        _fields_ = [("length", ctypes.c_ulong), ("load", ctypes.c_ulong)] + [
            (n, ctypes.c_ulonglong) for n in ("total_phys", "avail_phys", "total_page", "avail_page",
                                              "total_virt", "avail_virt", "avail_ext")]
    st = Status()
    st.length = ctypes.sizeof(st)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(st))
    return st.avail_page / 2**30


def wait_for_memory():
    if free_virtual_gb() < MIN_FREE_GB:
        print(f"{time.strftime('%H:%M')} WAITING: {free_virtual_gb():.1f} GB virtual memory free, "
              f"need {MIN_FREE_GB}", flush=True)
        while free_virtual_gb() < MIN_FREE_GB:
            time.sleep(20)


def run(out_name, *argv):
    out = os.path.join(ROOT, "results_v2", out_name)
    if not os.path.exists(out):
        log = os.path.join(ROOT, "results_v2", "logs", out_name.replace("/", "_") + ".log")
        os.makedirs(os.path.dirname(log), exist_ok=True)
        for attempt in range(1, ATTEMPTS + 1):
            wait_for_memory()
            print(time.strftime("%H:%M"), "RUN", *argv, flush=True)
            with open(log, "w", encoding="utf-8") as f:
                code = subprocess.call([sys.executable, "-X", "utf8", os.path.join(ROOT, "training", "train_v2.py"), *argv],
                                       stdout=f, stderr=subprocess.STDOUT)
            if code == 0:
                break
            print(f"FAILED (exit {code}, attempt {attempt}), see {log}", flush=True)
            time.sleep(60)
        else:
            sys.exit(1)
    with open(out, encoding="utf-8") as f:
        return json.load(f)


def main():
    best_lr = {}
    for m in MODELS:
        losses = {lr: run(f"pilot/{m}_seed42_lr{lr}.json", "--model", m, "--lr", str(lr),
                          "--tag", "pilot", "--val-only")["best_val_loss"] for lr in LRS}
        best_lr[m] = min(losses, key=losses.get)
        print(m, "validation loss by learning rate:", losses, "->", best_lr[m], flush=True)
    for seed in SEEDS:
        for m in MODELS:
            extra = ["--save-model"] if seed == 42 else []
            r = run(f"final/{m}_seed{seed}.json", "--model", m, "--lr", str(best_lr[m]),
                    "--seed", str(seed), "--tag", "final", *extra)
            k = r["metrics"]
            print(m, seed, "val_loss %.4f test %.3f real %.3f negation %.3f" % (
                r["best_val_loss"], k["test_accuracy"], k["real_accuracy"], k["MFT_NEGATION_CONTRAST"]), flush=True)


if __name__ == "__main__":
    main()
