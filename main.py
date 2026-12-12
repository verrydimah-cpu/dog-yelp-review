import os

LINE = (
    "★★★☆☆ He apologises to Kevin the robot vacuum when it bumps him; "
    "stepped on my actual tail Tuesday and called me 'underfoot.' "
    "But he saves me the yoghurt lid to lick. This regular stays."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
