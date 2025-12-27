import sys
import os
from antlr4 import InputStream, CommonTokenStream
from realization.StringLangLexer import StringLangLexer
from realization.StringLangParser import StringLangParser
from realization.StringLangSemanticVisitor import SemanticVisitor
from realization.CompilerVisitor import CompilerVisitor

def main(input_file):
    # 1. Чтение файла
    with open(input_file, 'r', encoding='utf-8') as f:
        code = f.read()

    # 2. Лексический и Синтаксический анализ
    input_stream = InputStream(code)
    lexer = StringLangLexer(input_stream)
    token_stream = CommonTokenStream(lexer)
    parser = StringLangParser(token_stream)
    tree = parser.program()

    if parser.getNumberOfSyntaxErrors() > 0:
        print("Ошибка: Синтаксические ошибки обнаружены.")
        return

    # 3. Семантический анализ
    semantic_visitor = SemanticVisitor()
    semantic_visitor.visit(tree)
    if semantic_visitor.errors:
        for err in semantic_visitor.errors:
            print(err)
        return

    # 4. Генерация кода JVM 
    compiler = CompilerVisitor()
    jasmin_code = compiler.visit(tree)

    # 5. Сохранение в .j файл
    output_name = "Main.j"
    with open(output_name, 'w') as f:
        f.write(jasmin_code)
    
    print(f"Готово! Файл {output_name} создан.")
    print("Теперь выполните: java -jar jasmin.jar Main.j && java Main")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        main(sys.argv[1])
    else:
        print("Использование: python compiler.py examples/ex1.txt")