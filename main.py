import os

LINE = "The elf labeled every box 'miscellaneous' — I delivered mystery, which is technically the best gift of all."


def main():
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt', 'w', encoding='utf-8').write(LINE + '\n')


if __name__ == '__main__':
    main()
