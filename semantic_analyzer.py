from antlr4 import InputStream, CommonTokenStream
from realization.StringLangLexer import StringLangLexer
from realization.StringLangParser import StringLangParser
from realization.StringLangSemanticVisitor import SemanticVisitor
from antlr4.error.ErrorListener import ErrorListener
import os

class PrettyErrorListener(ErrorListener):
    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        print(f"СИНТАКСИЧЕСКАЯ ошибка | Строка {line}:{column} | {msg}")
        if offendingSymbol and offendingSymbol.text:
            print(f"    Неожиданный токен: '{offendingSymbol.text}'")


def analyze_file(filepath: str):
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

    tree = parser.program()

    if parser.getNumberOfSyntaxErrors() > 0:
        print(f"Найдено синтаксических ошибок: {parser.getNumberOfSyntaxErrors()}")
        return

    # Семантический анализ
    visitor = SemanticVisitor()
    visitor.visit(tree)

    if visitor.errors:
        for err in visitor.errors:
            print(err)
        print(f"Найдено семантических ошибок: {len(visitor.errors)}")
    else:
        print("Семантический анализ пройден успешно!")

if __name__ == "__main__":
    print("ПРАВИЛЬНЫЕ ПРИМЕРЫ".center(60, "="))
    for f in ["ex1.txt", "ex2.txt", "ex3.txt"]:
        analyze_file(os.path.join("examples", f))

    print("\nОШИБОЧНЫЕ ПРИМЕРЫ".center(60, "="))
    for f in sorted(os.listdir("error_examples")):  # сортируем для стабильного вывода
        analyze_file(os.path.join("error_examples", f))