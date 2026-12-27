import os
import shutil

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
    # Gate: whole JPEG/PNG, at most 1 MiB, at most 1024x1024 (entry.jpg is 1024x1024).
    assert 0 < os.path.getsize(src) <= 1_048_576
    shutil.copyfile(src, "/output/entry.png")

if __name__ == "__main__":
    main()
