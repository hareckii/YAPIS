# Generated from StringLang.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .StringLangParser import StringLangParser
else:
    from StringLangParser import StringLangParser

# This class defines a complete generic visitor for a parse tree produced by StringLangParser.

class StringLangBaseVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by StringLangParser#program.
    def visitProgram(self, ctx:StringLangParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#procDeclaration.
    def visitProcDeclaration(self, ctx:StringLangParser.ProcDeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#template.
    def visitTemplate(self, ctx:StringLangParser.TemplateContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#paramList.
    def visitParamList(self, ctx:StringLangParser.ParamListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#parameter.
    def visitParameter(self, ctx:StringLangParser.ParameterContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#typeName.
    def visitTypeName(self, ctx:StringLangParser.TypeNameContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#block.
    def visitBlock(self, ctx:StringLangParser.BlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#statement.
    def visitStatement(self, ctx:StringLangParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#varDeclaration.
    def visitVarDeclaration(self, ctx:StringLangParser.VarDeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#assignment.
    def visitAssignment(self, ctx:StringLangParser.AssignmentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#writeCall.
    def visitWriteCall(self, ctx:StringLangParser.WriteCallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#ifStatement.
    def visitIfStatement(self, ctx:StringLangParser.IfStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#whileStatement.
    def visitWhileStatement(self, ctx:StringLangParser.WhileStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#procCall.
    def visitProcCall(self, ctx:StringLangParser.ProcCallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#argList.
    def visitArgList(self, ctx:StringLangParser.ArgListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#ReadFunc.
    def visitReadFunc(self, ctx:StringLangParser.ReadFuncContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#CharLiteral.
    def visitCharLiteral(self, ctx:StringLangParser.CharLiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#FindFunc.
    def visitFindFunc(self, ctx:StringLangParser.FindFuncContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#RelExpr.
    def visitRelExpr(self, ctx:StringLangParser.RelExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#SliceFunc.
    def visitSliceFunc(self, ctx:StringLangParser.SliceFuncContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#UnaryExpr.
    def visitUnaryExpr(self, ctx:StringLangParser.UnaryExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#IndexExpr.
    def visitIndexExpr(self, ctx:StringLangParser.IndexExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#MulDivExpr.
    def visitMulDivExpr(self, ctx:StringLangParser.MulDivExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#StringLiteral.
    def visitStringLiteral(self, ctx:StringLangParser.StringLiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#LengthFunc.
    def visitLengthFunc(self, ctx:StringLangParser.LengthFuncContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#CastExpr.
    def visitCastExpr(self, ctx:StringLangParser.CastExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#VarExpr.
    def visitVarExpr(self, ctx:StringLangParser.VarExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#IntLiteral.
    def visitIntLiteral(self, ctx:StringLangParser.IntLiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#SplitFunc.
    def visitSplitFunc(self, ctx:StringLangParser.SplitFuncContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#ParenExpr.
    def visitParenExpr(self, ctx:StringLangParser.ParenExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#AddSubExpr.
    def visitAddSubExpr(self, ctx:StringLangParser.AddSubExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by StringLangParser#ReplaceFunc.
    def visitReplaceFunc(self, ctx:StringLangParser.ReplaceFuncContext):
        return self.visitChildren(ctx)



del StringLangParser