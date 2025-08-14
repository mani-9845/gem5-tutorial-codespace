import os
import subprocess

GEM5_PATH = "/workspaces/gem5-tutorial-codespace/gem5/build/X86/gem5.opt"
CONFIG_SCRIPT = "/workspaces/gem5-tutorial-codespace/matrixmul.py"
OUTPUT_DIR = "/workspaces/gem5-tutorial-codespace/results"

cpu_models = [ "O3"]
frequencies = [f"{freq}MHz" for freq in range(800, 1401, 200)]
memories = [ "DDR3_1600"]

os.makedirs(OUTPUT_DIR, exist_ok=True)

for cpu in cpu_models:
    for freq in frequencies:
        for mem in memories:
            run_name = f"{cpu}{freq}{mem}"
            outdir = os.path.join(OUTPUT_DIR, run_name)
            os.makedirs(outdir, exist_ok=True)

            cmd = [
                GEM5_PATH,
                "--outdir", outdir,
                CONFIG_SCRIPT,
                "--clk-freq", freq,
                "--cpu-type", cpu,
                "--mem-type", mem
            ]

            print(f"Running: {run_name}")
            subprocess.run(cmd)