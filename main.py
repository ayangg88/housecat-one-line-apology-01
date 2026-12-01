import os

# One-line entry for the housecat apology bounty: the cat blames the human
# for leaving coffee by the warmest spot, and gravity for doing the rest.
ENTRY = "You left a full cup beside the warmest spot in the house, so I simply let gravity deliver it to the keyboard you love more than me."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
