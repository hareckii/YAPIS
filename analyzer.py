from antlr4 import (
    InputStream,
    CommonTokenStream
    )
from realization.StringLangLexer import StringLangLexer
from realization.StringLangParser import StringLangParser
from antlr4.error.ErrorListener import ErrorListener
import os

class PrettyErrorListener(ErrorListener):
    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        print(f"Строка {line}:{column} - ошибка: {msg}")
        if offendingSymbol is not None and offendingSymbol.text is not None:
            print(f"    Неожиданный символ: '{offendingSymbol.text}'")
        underline = " " * column + "^"
        print(f"    {underline}")

    def reportAmbiguity(self, recognizer, dfa, startIndex, stopIndex, exact, ambigAlts, configs):
        pass

    def reportAttemptingFullContext(self, recognizer, dfa, startIndex, stopIndex, conflictingAlts, configs):
        pass

    def reportContextSensitivity(self, recognizer, dfa, startIndex, stopIndex, prediction, configs):
        pass

def parse_file(filepath: str):
    print(f"\n=== Анализ файла: {filepath} ===")
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            code = f.read()
    except FileNotFoundError:
        print("Файл не найден!")
        return

    input_stream = InputStream(code)
    lexer = StringLangLexer(input_stream)
    token_stream = CommonTokenStream(lexer)
    parser = StringLangParser(token_stream)

    parser.removeErrorListeners()
    parser.addErrorListener(PrettyErrorListener())

    parser.program()

    if parser.getNumberOfSyntaxErrors() == 0:
        print("Код успешно распарсен! Синтаксических ошибок нет.")
    else:
        print(f"Обнаружено ошибок: {parser.getNumberOfSyntaxErrors()}")

if __name__ == "__main__":
    # Правильные примеры
    print("ПРАВИЛЬНЫЕ ПРИМЕРЫ".center(50, "="))
    for filename in ["ex1.txt", "ex2.txt", "ex3.txt"]:
        parse_file(os.path.join("examples", filename))

    # Ошибочные примеры
    print("\nОШИБОЧНЫЕ ПРИМЕРЫ".center(50, "="))
    for filename in ["err1_missing_semicolon.txt", "err2_bad_if.txt", "err3_unknown_keyword.txt"]:
        parse_file(os.path.join("error_examples", filename))