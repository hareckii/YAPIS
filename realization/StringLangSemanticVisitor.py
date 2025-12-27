from realization.StringLangBaseVisitor import StringLangBaseVisitor

class Type:
    STRING = "string"
    CHAR = "char"
    INT = "int"
    STRING_ARRAY = "string[]"
    UNKNOWN = "unknown"

class SemanticVisitor(StringLangBaseVisitor):
    def __init__(self):
        self.symbol_table = [{}]      # стек областей видимости (глобальная + локальные)
        self.proc_table = {}          # имя подпрограммы → информация (пока просто наличие + шаблон)
        self.errors = []

    def addError(self, ctx, message):
        line = ctx.start.line if ctx.start else 1
        self.errors.append(f"СЕМАНТИЧЕСКАЯ ошибка | Строка {line} | {message}")

    # ====================== Блоки ======================
    def visitBlock(self, ctx):
        self.symbol_table.append({})     # новая область
        result = super().visitBlock(ctx)
        self.symbol_table.pop()          # выходим из области
        return result

    # ====================== Объявление переменной ======================
    def visitVarDeclaration(self, ctx):
        type_name = self.getTypeName(ctx.typeName())
        var_name = ctx.ID().getText()

        if var_name in self.symbol_table[-1]:
            self.addError(ctx, f"Переменная '{var_name}' уже объявлена в этой области")

        self.symbol_table[-1][var_name] = type_name

        if ctx.expression():
            expr_type = self.visit(ctx.expression())
            if expr_type != Type.UNKNOWN and expr_type != type_name:
                self.addError(ctx, f"Несовместимые типы при инициализации: ожидалось {type_name}, получено {expr_type}")

    # ====================== Присваивание ======================
    def visitAssignment(self, ctx):
        left_type = self.visit(ctx.expression(0))
        right_type = self.visit(ctx.expression(1))
        if left_type != Type.UNKNOWN and right_type != Type.UNKNOWN and left_type != right_type:
            self.addError(ctx, f"Несовместимые типы в присваивании: {left_type} = {right_type}")

    # ====================== Переменная ======================
    def visitVarExpr(self, ctx):
        name = ctx.ID().getText()
        for scope in reversed(self.symbol_table):
            if name in scope:
                return scope[name]
        self.addError(ctx, f"Переменная '{name}' не объявлена")
        return Type.UNKNOWN

    # ====================== Литералы ======================
    def visitIntLiteral(self, ctx): return Type.INT
    def visitStringLiteral(self, ctx): return Type.STRING
    def visitCharLiteral(self, ctx): return Type.CHAR

    # ====================== Встроенные функции ======================
    def visitLengthFunc(self, ctx):
        arg_type = self.visit(ctx.expression())
        if arg_type not in [Type.STRING, Type.STRING_ARRAY]:
            self.addError(ctx, "Аргумент length должен быть string или string[]")
        return Type.INT

    def visitFindFunc(self, ctx): return Type.INT
    def visitSliceFunc(self, ctx): return Type.STRING
    def visitReplaceFunc(self, ctx): return Type.STRING
    def visitReadFunc(self, ctx): return Type.STRING

    def visitSplitFunc(self, ctx):
        s_type = self.visit(ctx.expression(0))
        delim_type = self.visit(ctx.expression(1))
        if s_type != Type.STRING:
            self.addError(ctx, "Первый аргумент split должен быть string")
        if delim_type not in [Type.CHAR, Type.STRING]:
            self.addError(ctx, "Второй аргумент split должен быть char или string")
        return Type.STRING_ARRAY

    def visitWriteCall(self, ctx):
        arg_type = self.visit(ctx.expression())
        if arg_type not in [Type.STRING, Type.CHAR, Type.INT]:
            self.addError(ctx, f"Аргумент write должен быть string, char или int, получено {arg_type}")

    # ====================== Операции ======================
    def visitAddSubExpr(self, ctx):
        left = self.visit(ctx.expression(0))
        right = self.visit(ctx.expression(1))
        op = ctx.op.text
        if op == '+':
            if left == Type.STRING and right in [Type.STRING, Type.CHAR]:
                return Type.STRING
            elif left == Type.INT and right == Type.INT:
                return Type.INT  # добавляем арифметику для int
        elif op == '-':
            if left == Type.STRING and right == Type.STRING:
                return Type.STRING
            elif left == Type.INT and right == Type.INT:
                return Type.INT
        self.addError(ctx, f"Операция '{op}' не применима к типам {left} и {right}")
        return Type.UNKNOWN

    def visitMulDivExpr(self, ctx):
        left = self.visit(ctx.expression(0))
        right = self.visit(ctx.expression(1))
        op = ctx.op.text
        if op == '*':
            if left == Type.STRING and right == Type.INT:
                return Type.STRING
        elif op == '\\':
            if left == Type.INT and right == Type.INT:
                return Type.INT
        self.addError(ctx, f"Операция '{op}' не применима к типам {left} и {right}")
        return Type.UNKNOWN

    def visitRelExpr(self, ctx):
        self.visit(ctx.expression(0))
        self.visit(ctx.expression(1))
        return Type.INT  # условно для условий if/while

    def visitIndexExpr(self, ctx):
        base_type = self.visit(ctx.expression(0))
        self.visit(ctx.expression(1))  # индекс должен быть int, но пока не проверяем строго
        if base_type == Type.STRING:
            return Type.CHAR
        elif base_type == Type.STRING_ARRAY:
            return Type.STRING
        else:
            self.addError(ctx, "Индексация применима только к string или string[]")
            return Type.UNKNOWN

    def visitCastExpr(self, ctx):
        return self.getTypeName(ctx.typeName())


    def visitProcDeclaration(self, ctx):
        proc_name = ctx.ID().getText()
        if proc_name in self.proc_table:
            self.addError(ctx, f"Подпрограмма '{proc_name}' уже объявлена")

        template_param = ctx.template().ID().getText() if ctx.template() else None
        self.proc_table[proc_name] = {"template": template_param}

        # Новая локальная область для тела процедуры
        self.symbol_table.append({})

        # Добавляем параметры как локальные переменные
        if ctx.paramList():
            for param_ctx in ctx.paramList().parameter():
                param_mode = param_ctx.children[0].getText()  # 'val' или 'res'
                param_name = param_ctx.ID().getText()
                param_type = self.getTypeName(param_ctx.typeName())
                self.symbol_table[-1][param_name] = param_type

        # Обрабатываем тело (block)
        self.visit(ctx.block())

        # Выходим из локальной области
        self.symbol_table.pop()

    def visitProcCall(self, ctx):
        name = ctx.ID().getText()
        if name not in self.proc_table:
            self.addError(ctx, f"Подпрограмма '{name}' не объявлена")

    # ====================== Условия и циклы ======================
    def visitIfStatement(self, ctx):
        cond_type = self.visit(ctx.expression())
        if cond_type != Type.INT:
            self.addError(ctx, "Условие в if должно иметь тип int")
        self.visit(ctx.statement(0))
        self.visit(ctx.statement(1))

    def visitWhileStatement(self, ctx):
        cond_type = self.visit(ctx.expression())
        if cond_type != Type.INT:
            self.addError(ctx, "Условие в while должно иметь тип int")
        self.visit(ctx.statement())

    # ====================== Вспомогательная функция ======================
    def getTypeName(self, type_ctx):
        if not type_ctx:
            return Type.UNKNOWN
        if type_ctx.ID():
            return type_ctx.ID().getText()  # шаблонный параметр T
        text = type_ctx.getText()
        return Type.STRING_ARRAY if text == "string[]" else text