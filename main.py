import os

# Worst excuse for replying "k": the replier spent the missing attention betraying the message.
ENTRY_TEXT = "Sorry, 'k' was all I had — my other thumb was busy forwarding your 3 paragraphs to Maya's 9-person group chat for a roast vote."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
