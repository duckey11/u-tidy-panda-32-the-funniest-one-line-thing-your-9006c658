import os

LINE = "Goodbye, Maya, I'm taking your 47 tabs and final_thesis.docx with me, and your charger was touching me all along."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
