from pathlib import Path
from logger import write_log

SAMPLES_DIR = Path("samples")
SIMULATION_SUFFIX = ".simulated"


def ensure_sample_files():
    SAMPLES_DIR.mkdir(exist_ok=True)

    files = {
        "test_document_1.txt": "Confidential financial report - demo content.\n",
        "test_document_2.txt": "Internal employee note - demo content.\n"
    }

    for filename, content in files.items():
        file_path = SAMPLES_DIR / filename
        if not file_path.exists():
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(content)
            write_log(f"Sample file created: {file_path}")


def simulate_file_modification():
    ensure_sample_files()

    txt_files = list(SAMPLES_DIR.glob("*.txt"))

    if not txt_files:
        print("No sample files found.")
        return

    for file_path in txt_files:
        simulated_file = file_path.with_suffix(file_path.suffix + SIMULATION_SUFFIX)

        with open(file_path, "r", encoding="utf-8") as original:
            content = original.read()

        simulated_content = (
            "=== SAFE THREAT BEHAVIOR SIMULATION ===\n"
            f"Original content:\n{content}"
        )

        with open(simulated_file, "w", encoding="utf-8") as simulated:
            simulated.write(simulated_content)

        write_log(f"Simulated file generated: {simulated_file}")

    print("Simulation completed safely.")