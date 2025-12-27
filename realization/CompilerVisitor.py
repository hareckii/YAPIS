from realization.StringLangBaseVisitor import StringLangBaseVisitor
from realization.StringLangParser import StringLangParser

class CompilerVisitor(StringLangBaseVisitor):
    def __init__(self, filename="Main"):
        self.filename = filename
        self.output = []
        self.label_count = 0
        self.locals = {}
        self.var_types = {}
        self.next_local = 0
        self.methods = []
        self.program_ctx = None
        self.proc_impls = {}

    def emit(self, instruction):
        self.output.append(f"    {instruction}")

    def get_new_label(self):
        self.label_count += 1
        return f"L{self.label_count}"

    def jvm_type(self, t):
        mapping = {'int': 'I', 'char': 'C', 'string': 'Ljava/lang/String;', 'string[]': '[Ljava/lang/String;'}
        return mapping.get(t, t)

    def infer_type(self, ctx):
        if isinstance(ctx, StringLangParser.StringLiteralContext): return 'string'
        if isinstance(ctx, StringLangParser.IntLiteralContext): return 'int'
        if isinstance(ctx, StringLangParser.CharLiteralContext): return 'char'
        if isinstance(ctx, StringLangParser.VarExprContext):
            name = ctx.ID().getText()
            t = self.var_types.get(name)
            if t == 'I': return 'int'
            if t == 'C': return 'char'
            if t == 'Ljava/lang/String;': return 'string'
            if t == '[Ljava/lang/String;': return 'string[]'
        if isinstance(ctx, StringLangParser.IndexExprContext):
            base_type = self.infer_type(ctx.expression(0))
            if base_type == 'string': return 'char'
            if base_type == 'string[]': return 'string'
        if isinstance(ctx, StringLangParser.AddSubExprContext):
            if self.is_int_expression(ctx): return 'int'
            return 'string'
        if isinstance(ctx, StringLangParser.MulDivExprContext):
            if self.is_int_expression(ctx): return 'int'
            return 'string'
        if isinstance(ctx, StringLangParser.LengthFuncContext): return 'int'
        if isinstance(ctx, StringLangParser.FindFuncContext): return 'int'
        if isinstance(ctx, StringLangParser.SliceFuncContext): return 'string'
        if isinstance(ctx, StringLangParser.SplitFuncContext): return 'string[]'
        if isinstance(ctx, StringLangParser.ReplaceFuncContext): return 'string'
        if isinstance(ctx, StringLangParser.ReadFuncContext): return 'string'
        if isinstance(ctx, StringLangParser.CastExprContext):
            return ctx.typeName().getText()
        if isinstance(ctx, StringLangParser.UnaryExprContext):
            expr_type = self.infer_type(ctx.expression())
            if expr_type in ('int', 'char'):
                return 'int'
            return expr_type
        return 'unknown'

    def is_int_expression(self, ctx):
        t = self.infer_type(ctx)
        return t == 'int' or t == 'char'

    def is_char_expression(self, ctx):
        return self.infer_type(ctx) == 'char'

    def is_array_expression(self, ctx):
        return self.infer_type(ctx) == 'string[]'

    def is_string_expression(self, ctx):
        return self.infer_type(ctx) == 'string'

    def visitProgram(self, ctx: StringLangParser.ProgramContext):
        self.program_ctx = ctx
        self.output.append(f".class public {self.filename}")
        self.output.append(".super java/lang/Object")
        self.output.append("")

        self.output.append(".method public <init>()V")
        self.emit("aload_0")
        self.emit("invokespecial java/lang/Object/<init>()V")
        self.emit("return")
        self.output.append(".end method")
        self.output.append("")

        procs = ctx.procDeclaration() or []

        for proc in procs:
            self.monomorphize_proc(proc)

        for proc in procs:
            self.generate_proc_method(proc)

        self.output.append(".method public static main([Ljava/lang/String;)V")
        self.output.append("    .limit stack 200")
        self.output.append("    .limit locals 200")

        self.locals = {}
        self.var_types = {}
        self.next_local = 1

        for stmt in ctx.statement():
            self.visit(stmt)

        self.emit("return")
        self.output.append(".end method")

        self.output.extend(self.methods)

        return "\n".join(self.output)

    def monomorphize_proc(self, proc_ctx):
        name = proc_ctx.ID().getText()
        template = proc_ctx.template() is not None

        if not template:
            self.proc_impls[(name, None)] = name
            return

        calls = self.find_proc_calls(name)
        used_types = set()

        for call in calls:
            args = call.argList().expression() if call.argList() else []
            if len(args) >= 2:
                delim_type = self.infer_type(args[1])
                used_types.add(delim_type)

        if not used_types:
            used_types.add('char')

        for t in used_types:
            self.proc_impls[(name, t)] = f"{name}_{t}"


    def find_proc_calls(self, proc_name):
        calls = []
        def walk(node):
            if node is None:
                return
            if isinstance(node, StringLangParser.ProcCallContext) and node.ID().getText() == proc_name:
                calls.append(node)
            for i in range(node.getChildCount()):
                walk(node.getChild(i))
        walk(self.program_ctx)
        return calls

    def generate_proc_method(self, proc_ctx):
        name = proc_ctx.ID().getText()
        template = proc_ctx.template() is not None
        t_param = proc_ctx.template().ID().getText() if template else None

        instances = [k for k in self.proc_impls if k[0] == name]

        for key in instances:
            subst_type = key[1]
            method_name = self.proc_impls[key]

            params = proc_ctx.paramList().parameter() if proc_ctx.paramList() else []
            param_desc = ""

            self.locals = {}
            self.var_types = {}
            self.next_local = 0

            for p in params:
                mode = p.getChild(0).getText()  # val or res
                p_name = p.ID().getText()
                p_type = p.typeName().getText()
                if template and p_type == t_param:
                    actual_type = subst_type
                else:
                    actual_type = p_type
                jvm_d = self.jvm_type(actual_type)
                param_desc += jvm_d
                self.locals[p_name] = self.next_local
                self.var_types[p_name] = jvm_d
                self.next_local += 1

            method_out = []
            method_out.append(f".method private static {method_name}({param_desc})V")
            method_out.append("    .limit stack 200")
            method_out.append("    .limit locals 200")

            old_out = self.output
            self.output = method_out

            self.visit(proc_ctx.block())

            self.emit("return")
            method_out.append(".end method")
            method_out.append("")

            self.methods.extend(method_out)
            self.output = old_out

    def visitProcCall(self, ctx):
        name = ctx.ID().getText()
        args = ctx.argList().expression() if ctx.argList() else []

        subst = None
        if len(args) >= 2:
            subst = self.infer_type(args[1])

        method_name = self.proc_impls.get((name, subst), name)

        for a in args:
            self.visit(a)

        if subst == 'char':
            desc = "(Ljava/lang/String;C[Ljava/lang/String;)V"
        else:
            desc = "(Ljava/lang/String;Ljava/lang/String;[Ljava/lang/String;)V"

        self.emit(f"invokestatic {self.filename}/{method_name}{desc}")

    def visitBlock(self, ctx):
        old_l = self.locals.copy()
        old_t = self.var_types.copy()
        old_n = self.next_local
        for s in ctx.statement():
            self.visit(s)
        self.locals = old_l
        self.var_types = old_t
        self.next_local = old_n

    def visitVarDeclaration(self, ctx):
        t_str = ctx.typeName().getText()
        jvm_t = self.jvm_type(t_str)
        name = ctx.ID().getText()

        idx = self.next_local
        self.locals[name] = idx
        self.var_types[name] = jvm_t
        self.next_local += 1

        if ctx.INT():
            size = int(ctx.INT().getText())
            self.emit(f"bipush {size}")
            self.emit("anewarray java/lang/String")
            self.emit(f"astore {idx}")
            return

        if ctx.expression():
            self.visit(ctx.expression())
        else:
            if jvm_t in "IC":
                self.emit("iconst_0")
            elif jvm_t.startswith('['):
                self.emit("aconst_null")
            else:
                self.emit('ldc ""')

        store_op = "istore" if jvm_t in "IC" else "astore"
        self.emit(f"{store_op} {idx}")

    def visitAssignment(self, ctx):
        left = ctx.expression(0)
        right = ctx.expression(1)

        if isinstance(left, StringLangParser.VarExprContext):
            self.visit(right)
            name = left.ID().getText()
            idx = self.locals[name]
            t = self.var_types[name]
            store_op = "istore" if t in "IC" else "astore"
            self.emit(f"{store_op} {idx}")
        elif isinstance(left, StringLangParser.IndexExprContext):
            self.visit(left.expression(0))
            self.visit(left.expression(1))
            self.visit(right)
            self.emit("aastore")
        else:
            pass  # error

    def visitVarExpr(self, ctx):
        name = ctx.ID().getText()
        idx = self.locals[name]
        t = self.var_types[name]
        op = "iload" if t in "IC" else "aload"
        self.emit(f"{op} {idx}")

    def visitAddSubExpr(self, ctx):
        left_ctx = ctx.expression(0)
        right_ctx = ctx.expression(1)
        is_int = self.is_int_expression(left_ctx) and self.is_int_expression(right_ctx)
        self.visit(left_ctx)
        self.visit(right_ctx)
        op = ctx.op.text
        if op == '+':
            if is_int:
                self.emit("iadd")
            else:
                self.emit("invokevirtual java/lang/String/concat(Ljava/lang/String;)Ljava/lang/String;")
        elif op == '-':
            if is_int:
                self.emit("isub")
            else:
                self.emit("ldc \"\"")
                self.emit("invokevirtual java/lang/String/replace(Ljava/lang/CharSequence;Ljava/lang/CharSequence;)Ljava/lang/String;")

    def visitMulDivExpr(self, ctx):
        left_ctx = ctx.expression(0)
        right_ctx = ctx.expression(1)
        self.visit(left_ctx)
        self.visit(right_ctx)
        op = ctx.op.text
        if op == '*':
            if self.is_int_expression(left_ctx):
                self.emit("imul")
            else:
                self.emit("invokevirtual java/lang/String/repeat(I)Ljava/lang/String;")
        elif op == '\\':
            self.emit("idiv")

    def visitIndexExpr(self, ctx):
        self.visit(ctx.expression(0))
        self.visit(ctx.expression(1))
        if self.is_array_expression(ctx.expression(0)):
            self.emit("aaload")
        else:
            self.emit("invokevirtual java/lang/String/charAt(I)C")

    def visitRelExpr(self, ctx):
        left = ctx.expression(0)
        right = ctx.expression(1)
        is_int = self.is_int_expression(left) and self.is_int_expression(right)

        self.visit(left)
        self.visit(right)

        true_l = self.get_new_label()
        end_l = self.get_new_label()
        op = ctx.op.text

        if is_int:
            # Числовое сравнение: используем if_icmp...
            cmds = {
                '==': 'if_icmpeq',
                '!=': 'if_icmpne',
                '>':  'if_icmpgt',
                '<':  'if_icmplt',
                '>=': 'if_icmpge',
                '<=': 'if_icmple'
            }
            cmd = cmds.get(op, 'if_icmpeq')
            self.emit(f"{cmd} {true_l}")
        else:
            # Строковое сравнение
            self.emit("invokevirtual java/lang/String/compareTo(Ljava/lang/String;)I")
            cmds = {
                '==': 'ifeq',
                '!=': 'ifne',
                '>':  'ifgt',
                '<':  'iflt',
                '>=': 'ifge',
                '<=': 'ifle'
            }
            cmd = cmds.get(op, 'ifeq')
            self.emit(f"{cmd} {true_l}")

        self.emit("iconst_0")
        self.emit(f"goto {end_l}")
        self.output.append(f"{true_l}:")
        self.emit("iconst_1")
        self.output.append(f"{end_l}:")

    def visitCastExpr(self, ctx):
        self.visit(ctx.expression())
        expr_type = self.infer_type(ctx.expression())
        target = ctx.typeName().getText()
        if target == 'string':
            if expr_type == 'char':
                self.emit("invokestatic java/lang/String/valueOf(C)Ljava/lang/String;")
        elif target == 'char':
            if expr_type == 'int':
                self.emit("i2c")
        # else no-op

    def visitSplitFunc(self, ctx):
        self.visit(ctx.expression(0))
        self.visit(ctx.expression(1))
        self.emit("invokevirtual java/lang/String/split(Ljava/lang/String;)[Ljava/lang/String;")

    def visitLengthFunc(self, ctx):
        self.visit(ctx.expression())
        if self.is_array_expression(ctx.expression()):
            self.emit("arraylength")
        else:
            self.emit("invokevirtual java/lang/String/length()I")

    def visitFindFunc(self, ctx):
        self.visit(ctx.expression(0))
        self.visit(ctx.expression(1))
        self.emit("invokevirtual java/lang/String/indexOf(Ljava/lang/String;)I")

    def visitSliceFunc(self, ctx):
        self.visit(ctx.expression(0))
        self.visit(ctx.expression(1))
        self.visit(ctx.expression(2))
        self.emit("invokevirtual java/lang/String/substring(II)Ljava/lang/String;")

    def visitReplaceFunc(self, ctx):
        self.visit(ctx.expression(0))
        self.visit(ctx.expression(1))
        self.visit(ctx.expression(2))
        self.emit("invokevirtual java/lang/String/replace(Ljava/lang/CharSequence;Ljava/lang/CharSequence;)Ljava/lang/String;")

    def visitReadFunc(self, ctx):
        self.emit("new java/util/Scanner")
        self.emit("dup")
        self.emit("getstatic java/lang/System/in Ljava/io/InputStream;")
        self.emit("invokespecial java/util/Scanner/<init>(Ljava/io/InputStream;)V")
        self.emit("invokevirtual java/util/Scanner/nextLine()Ljava/lang/String;")

    def visitStringLiteral(self, ctx):
        self.emit(f"ldc {ctx.STRING().getText()}")

    def visitIntLiteral(self, ctx):
        self.emit(f"ldc {ctx.INT().getText()}")

    def visitCharLiteral(self, ctx):
        c = ctx.CHAR().getText()[1]
        self.emit(f"bipush {ord(c)}")

    def visitWriteCall(self, ctx):
        self.emit("getstatic java/lang/System/out Ljava/io/PrintStream;")
        expr = ctx.expression()
        self.visit(expr)
        expr_type = self.infer_type(expr)
        if expr_type == 'char':
            self.emit("invokevirtual java/io/PrintStream/println(C)V")
        elif expr_type == 'int':
            self.emit("invokevirtual java/io/PrintStream/println(I)V")
        else:
            self.emit("invokevirtual java/io/PrintStream/println(Ljava/lang/String;)V")

    def visitIfStatement(self, ctx):
        else_l = self.get_new_label()
        end_l = self.get_new_label()
        self.visit(ctx.expression())
        self.emit(f"ifeq {else_l}")
        self.visit(ctx.statement(0))
        self.emit(f"goto {end_l}")
        self.output.append(f"{else_l}:")
        self.visit(ctx.statement(1))
        self.output.append(f"{end_l}:")

    def visitWhileStatement(self, ctx):
        start = self.get_new_label()
        exit_l = self.get_new_label()
        self.output.append(f"{start}:")
        self.visit(ctx.expression())
        self.emit(f"ifeq {exit_l}")
        self.visit(ctx.statement())
        self.emit(f"goto {start}")
        self.output.append(f"{exit_l}:")
    
    def visitUnaryExpr(self, ctx):
        self.visit(ctx.expression())
        if ctx.op.text == '-':
            self.emit("ineg")
        elif ctx.op.text == '!':
            self.emit("iconst_1")
            self.emit("ixor")

    def visitParenExpr(self, ctx):
        self.visit(ctx.expression())