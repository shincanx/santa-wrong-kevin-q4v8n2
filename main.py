import os

TEXT = "Sorry I'm late; I delivered to the wrong Kevin again — there are forty of you and none of you label the house."

def main():
    output_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)

if __name__ == "__main__":
    main()
