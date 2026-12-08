from pathlib import Path
import os

from dotenv import load_dotenv

load_dotenv()


def main():
    project_name = os.getenv(
        "PROJECT_NAME",
        "NRB Economic Intelligence"
    )

    print("=" * 55)
    print(project_name)
    print("Central Bank Analytics Platform")
    print("=" * 55)

    required_dirs = [
        "data/raw",
        "data/processed",
        "data/synthetic",
        "reports",
    ]

    for directory in required_dirs:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"[OK] Directory ready: {directory}")

    print("\nApplication initialized successfully.")


if __name__ == "__main__":
    main()
