# Generated from StringLang.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .StringLangParser import StringLangParser
else:
    from StringLangParser import StringLangParser

# This class defines a complete listener for a parse tree produced by StringLangParser.
class StringLangListener(ParseTreeListener):

    # Enter a parse tree produced by StringLangParser#program.
    def enterProgram(self, ctx:StringLangParser.ProgramContext):
        pass

    # Exit a parse tree produced by StringLangParser#program.
    def exitProgram(self, ctx:StringLangParser.ProgramContext):
        pass


    # Enter a parse tree produced by StringLangParser#procDeclaration.
    def enterProcDeclaration(self, ctx:StringLangParser.ProcDeclarationContext):
        pass

    # Exit a parse tree produced by StringLangParser#procDeclaration.
    def exitProcDeclaration(self, ctx:StringLangParser.ProcDeclarationContext):
        pass


    # Enter a parse tree produced by StringLangParser#template.
    def enterTemplate(self, ctx:StringLangParser.TemplateContext):
        pass

    # Exit a parse tree produced by StringLangParser#template.
    def exitTemplate(self, ctx:StringLangParser.TemplateContext):
        pass


    # Enter a parse tree produced by StringLangParser#paramList.
    def enterParamList(self, ctx:StringLangParser.ParamListContext):
        pass

    # Exit a parse tree produced by StringLangParser#paramList.
    def exitParamList(self, ctx:StringLangParser.ParamListContext):
        pass


    # Enter a parse tree produced by StringLangParser#parameter.
    def enterParameter(self, ctx:StringLangParser.ParameterContext):
        pass

    # Exit a parse tree produced by StringLangParser#parameter.
    def exitParameter(self, ctx:StringLangParser.ParameterContext):
        pass


    # Enter a parse tree produced by StringLangParser#typeName.
    def enterTypeName(self, ctx:StringLangParser.TypeNameContext):
        pass

    # Exit a parse tree produced by StringLangParser#typeName.
    def exitTypeName(self, ctx:StringLangParser.TypeNameContext):
        pass


    # Enter a parse tree produced by StringLangParser#block.
    def enterBlock(self, ctx:StringLangParser.BlockContext):
        pass

    # Exit a parse tree produced by StringLangParser#block.
    def exitBlock(self, ctx:StringLangParser.BlockContext):
        pass


    # Enter a parse tree produced by StringLangParser#statement.
    def enterStatement(self, ctx:StringLangParser.StatementContext):
        pass

    # Exit a parse tree produced by StringLangParser#statement.
    def exitStatement(self, ctx:StringLangParser.StatementContext):
        pass


    # Enter a parse tree produced by StringLangParser#varDeclaration.
    def enterVarDeclaration(self, ctx:StringLangParser.VarDeclarationContext):
        pass

    # Exit a parse tree produced by StringLangParser#varDeclaration.
    def exitVarDeclaration(self, ctx:StringLangParser.VarDeclarationContext):
        pass


    # Enter a parse tree produced by StringLangParser#assignment.
    def enterAssignment(self, ctx:StringLangParser.AssignmentContext):
        pass

    # Exit a parse tree produced by StringLangParser#assignment.
    def exitAssignment(self, ctx:StringLangParser.AssignmentContext):
        pass


    # Enter a parse tree produced by StringLangParser#writeCall.
    def enterWriteCall(self, ctx:StringLangParser.WriteCallContext):
        pass

    # Exit a parse tree produced by StringLangParser#writeCall.
    def exitWriteCall(self, ctx:StringLangParser.WriteCallContext):
        pass


    # Enter a parse tree produced by StringLangParser#ifStatement.
    def enterIfStatement(self, ctx:StringLangParser.IfStatementContext):
        pass

    # Exit a parse tree produced by StringLangParser#ifStatement.
    def exitIfStatement(self, ctx:StringLangParser.IfStatementContext):
        pass


    # Enter a parse tree produced by StringLangParser#whileStatement.
    def enterWhileStatement(self, ctx:StringLangParser.WhileStatementContext):
        pass

    # Exit a parse tree produced by StringLangParser#whileStatement.
    def exitWhileStatement(self, ctx:StringLangParser.WhileStatementContext):
        pass


    # Enter a parse tree produced by StringLangParser#procCall.
    def enterProcCall(self, ctx:StringLangParser.ProcCallContext):
        pass

    # Exit a parse tree produced by StringLangParser#procCall.
    def exitProcCall(self, ctx:StringLangParser.ProcCallContext):
        pass


    # Enter a parse tree produced by StringLangParser#argList.
    def enterArgList(self, ctx:StringLangParser.ArgListContext):
        pass

    # Exit a parse tree produced by StringLangParser#argList.
    def exitArgList(self, ctx:StringLangParser.ArgListContext):
        pass


    # Enter a parse tree produced by StringLangParser#ReadFunc.
    def enterReadFunc(self, ctx:StringLangParser.ReadFuncContext):
        pass

    # Exit a parse tree produced by StringLangParser#ReadFunc.
    def exitReadFunc(self, ctx:StringLangParser.ReadFuncContext):
        pass


    # Enter a parse tree produced by StringLangParser#CharLiteral.
    def enterCharLiteral(self, ctx:StringLangParser.CharLiteralContext):
        pass

    # Exit a parse tree produced by StringLangParser#CharLiteral.
    def exitCharLiteral(self, ctx:StringLangParser.CharLiteralContext):
        pass


    # Enter a parse tree produced by StringLangParser#FindFunc.
    def enterFindFunc(self, ctx:StringLangParser.FindFuncContext):
        pass

    # Exit a parse tree produced by StringLangParser#FindFunc.
    def exitFindFunc(self, ctx:StringLangParser.FindFuncContext):
        pass


    # Enter a parse tree produced by StringLangParser#RelExpr.
    def enterRelExpr(self, ctx:StringLangParser.RelExprContext):
        pass

    # Exit a parse tree produced by StringLangParser#RelExpr.
    def exitRelExpr(self, ctx:StringLangParser.RelExprContext):
        pass


    # Enter a parse tree produced by StringLangParser#SliceFunc.
    def enterSliceFunc(self, ctx:StringLangParser.SliceFuncContext):
        pass

    # Exit a parse tree produced by StringLangParser#SliceFunc.
    def exitSliceFunc(self, ctx:StringLangParser.SliceFuncContext):
        pass


    # Enter a parse tree produced by StringLangParser#UnaryExpr.
    def enterUnaryExpr(self, ctx:StringLangParser.UnaryExprContext):
        pass

    # Exit a parse tree produced by StringLangParser#UnaryExpr.
    def exitUnaryExpr(self, ctx:StringLangParser.UnaryExprContext):
        pass


    # Enter a parse tree produced by StringLangParser#IndexExpr.
    def enterIndexExpr(self, ctx:StringLangParser.IndexExprContext):
        pass

    # Exit a parse tree produced by StringLangParser#IndexExpr.
    def exitIndexExpr(self, ctx:StringLangParser.IndexExprContext):
        pass


    # Enter a parse tree produced by StringLangParser#MulDivExpr.
    def enterMulDivExpr(self, ctx:StringLangParser.MulDivExprContext):
        pass

    # Exit a parse tree produced by StringLangParser#MulDivExpr.
    def exitMulDivExpr(self, ctx:StringLangParser.MulDivExprContext):
        pass


    # Enter a parse tree produced by StringLangParser#StringLiteral.
    def enterStringLiteral(self, ctx:StringLangParser.StringLiteralContext):
        pass

    # Exit a parse tree produced by StringLangParser#StringLiteral.
    def exitStringLiteral(self, ctx:StringLangParser.StringLiteralContext):
        pass


    # Enter a parse tree produced by StringLangParser#LengthFunc.
    def enterLengthFunc(self, ctx:StringLangParser.LengthFuncContext):
        pass

    # Exit a parse tree produced by StringLangParser#LengthFunc.
    def exitLengthFunc(self, ctx:StringLangParser.LengthFuncContext):
        pass


    # Enter a parse tree produced by StringLangParser#CastExpr.
    def enterCastExpr(self, ctx:StringLangParser.CastExprContext):
        pass

    # Exit a parse tree produced by StringLangParser#CastExpr.
    def exitCastExpr(self, ctx:StringLangParser.CastExprContext):
        pass


    # Enter a parse tree produced by StringLangParser#VarExpr.
    def enterVarExpr(self, ctx:StringLangParser.VarExprContext):
        pass

    # Exit a parse tree produced by StringLangParser#VarExpr.
    def exitVarExpr(self, ctx:StringLangParser.VarExprContext):
        pass


    # Enter a parse tree produced by StringLangParser#IntLiteral.
    def enterIntLiteral(self, ctx:StringLangParser.IntLiteralContext):
        pass

    # Exit a parse tree produced by StringLangParser#IntLiteral.
    def exitIntLiteral(self, ctx:StringLangParser.IntLiteralContext):
        pass


    # Enter a parse tree produced by StringLangParser#SplitFunc.
    def enterSplitFunc(self, ctx:StringLangParser.SplitFuncContext):
        pass

    # Exit a parse tree produced by StringLangParser#SplitFunc.
    def exitSplitFunc(self, ctx:StringLangParser.SplitFuncContext):
        pass


    # Enter a parse tree produced by StringLangParser#ParenExpr.
    def enterParenExpr(self, ctx:StringLangParser.ParenExprContext):
        pass

    # Exit a parse tree produced by StringLangParser#ParenExpr.
    def exitParenExpr(self, ctx:StringLangParser.ParenExprContext):
        pass


    # Enter a parse tree produced by StringLangParser#AddSubExpr.
    def enterAddSubExpr(self, ctx:StringLangParser.AddSubExprContext):
        pass

    # Exit a parse tree produced by StringLangParser#AddSubExpr.
    def exitAddSubExpr(self, ctx:StringLangParser.AddSubExprContext):
        pass


    # Enter a parse tree produced by StringLangParser#ReplaceFunc.
    def enterReplaceFunc(self, ctx:StringLangParser.ReplaceFuncContext):
        pass

    # Exit a parse tree produced by StringLangParser#ReplaceFunc.
    def exitReplaceFunc(self, ctx:StringLangParser.ReplaceFuncContext):
        pass



del StringLangParser