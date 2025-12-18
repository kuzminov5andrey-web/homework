#!/usr/bin/env python3
import sys
import yaml
from parser import parse_config

def main():
    input_text = sys.stdin.read()

    if not input_text.strip():
        print("Ошибка: входные данные пусты", file=sys.stderr)
        sys.exit(1)

    result = parse_config(input_text)

    if result is None:
        print("null")
    else:
        print(yaml.dump(result, allow_unicode=True))

if __name__ == "__main__":
    main()
