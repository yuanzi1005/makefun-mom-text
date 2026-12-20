# Mom Just Learned to Text: writes one mom-texting one-liner
# (max 120 characters) to /output/entry.txt and echoes it to stdout.
import os

LINE = ("HOW DO I TURN OFF THE SHOUTING. also you're my favorite today, "
        "don't tell the group chat. oops")


def main():
    if os.path.isdir('/output') or os.path.isdir('/input'):
        os.makedirs('/output', exist_ok=True)
        with open('/output/entry.txt', 'w', encoding='utf-8') as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == '__main__':
    main()
