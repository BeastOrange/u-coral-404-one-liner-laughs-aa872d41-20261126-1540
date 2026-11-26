import os

JOKE = "My smart fridge filed a restraining order - apparently opening it at 3am just to stare counts as emotional abuse."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(f"{JOKE}\n")


if __name__ == "__main__":
    main()
