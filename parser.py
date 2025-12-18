#!/usr/bin/env python3
import sys
import lark

GRAMMAR = r"""
start: statement* value?

statement: const_def

const_def: "def" NAME "=" value ";"

?value: array
      | expr_const
      | NUMBER
      | NAME        -> const_ref

array: "array" "(" [value ("," value)*] ")"

expr_const: "$[" OP value+ "]"

OP: "+" | "max" | "min"

COMMENT: /\\[^\n]*/
       | /\/\*[\s\S]*?\*\//

NUMBER: /[+-]?\d+/
NAME: /[_a-z]+/

%ignore COMMENT
%ignore /[ \t\r\n\f]+/
"""

class ConfigTransformer(lark.Transformer):
    def __init__(self):
        self.constants = {}

    def start(self, items):
        for item in reversed(items):
            if item is not None:
                return item
        return None

    def const_def(self, items):
        name, value = items
        self.constants[name] = value
        return None

    def NUMBER(self, token):
        return int(token)

    def NAME(self, token):
        return str(token)

    def const_ref(self, items):
        name = items[0]
        if name not in self.constants:
            raise ValueError(f"Неизвестная константа: {name}")
        return self.constants[name]

    def array(self, items):
        return list(items)

    def expr_const(self, items):
        op = items[0]
        args = items[1:]

        for arg in args:
            if not isinstance(arg, int):
                raise ValueError(f"Аргумент {arg} не является числом")

        if op == "+":
            return sum(args)
        if op == "max":
            return max(args)
        if op == "min":
            return min(args)

        raise ValueError(f"Неизвестная операция {op}")

    def OP(self, token):
        return str(token)

def parse_config(input_text):
    try:
        parser = lark.Lark(
            GRAMMAR,
            parser="lalr",
            transformer=ConfigTransformer()
        )
        return parser.parse(input_text)

    except lark.exceptions.UnexpectedCharacters as e:
        print(f"Синтаксическая ошибка: неожиданный символ '{e.char}'", file=sys.stderr)
        sys.exit(1)

    except lark.exceptions.UnexpectedToken as e:
        print(f"Синтаксическая ошибка: неожиданная лексема '{e.token}'", file=sys.stderr)
        sys.exit(1)

    except Exception as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)
