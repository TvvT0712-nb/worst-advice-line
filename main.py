import os
LINE = "Grandpa said never look a gift horse in the mouth; the free horse now eats $300 a month in hay."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
if __name__ == "__main__":
    main()
