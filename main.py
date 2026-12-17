import os

LINE = (
    "60g coarse coffee + 480g cold water (1:8), stir 10s, steep 14h, "
    "filter twice; serve 1:1 over ice. Secret: never squeeze the filter "
    "— bitterness hides there."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
