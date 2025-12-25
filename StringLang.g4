grammar StringLang;

// Точка входа
program
    : procDeclaration* statement* EOF
    ;

// Объявление подпрограммы
procDeclaration
    : 'proc' ID template? '(' paramList? ')' block
    ;

template
    : '<<' ID '>>'                    // <<T>>
    ;

paramList
    : parameter (',' parameter)*
    ;

parameter
    : ('val' | 'res') ID ':' typeName
    ;

typeName
    : 'string'
    | 'char'
    | 'int'
    | 'string[]'
    | ID                               // параметр шаблона, например T
    ;

block
    : '{' statement* '}'
    ;

statement
    : varDeclaration ';'
    | assignment ';'
    | writeCall ';'
    | ifStatement
    | whileStatement
    | procCall ';'
    | block
    ;

// Объявление переменной
varDeclaration
    : typeName ID ('[' INT ']' )? ('=' expression)?
    ;

// Присваивание
assignment
    : expression '=' expression
    ;

// write
writeCall
    : 'write' '(' expression ')'
    ;

// if (else обязателен)
ifStatement
    : 'if' '(' expression ')' statement 'else' statement
    ;

// while
whileStatement
    : 'while' '(' expression ')' statement
    ;

// Вызов подпрограммы (пока без явной инстанциации шаблона)
procCall
    : ID '(' argList? ')'
    ;

argList
    : expression (',' expression)*
    ;

// Выражения (исправлено и упрощено)
expression
    : '(' expression ')'                                       # ParenExpr
    | op=('-'|'!') expression                                  # UnaryExpr
    | expression '[' expression ']'                            # IndexExpr
    | expression op=('*'|'/'|'\\') expression                   # MulDivExpr
    | expression op=('+'|'-') expression                       # AddSubExpr
    | expression op=('>'|'<'|'>='|'<='|'=='|'!=') expression    # RelExpr
    | '(' typeName ')' expression                                  # CastExpr
    | 'length' '(' expression ')'                              # LengthFunc
    | 'find' '(' expression ',' expression ')'                 # FindFunc
    | 'slice' '(' expression ',' expression ',' expression ')' # SliceFunc
    | 'split' '(' expression ',' expression ')'                # SplitFunc
    | 'replace' '(' expression ',' expression ',' expression ')' # ReplaceFunc
    | 'read' '(' ')'                                           # ReadFunc
    | ID                                                       # VarExpr
    | INT                                                      # IntLiteral
    | STRING                                                   # StringLiteral
    | CHAR                                                     # CharLiteral
    ;

// Лексика
ID         : [a-zA-Z_][a-zA-Z0-9_]* ;
INT        : [0-9]+ ;
STRING     : '"' (~["\\] | '\\' .)* '"' ;
CHAR       : '\'' (~['\\] | '\\' .) '\'' ;

WS         : [ \t\r\n]+ -> skip ;
COMMENT    : '//' ~[\r\n]* -> skip ;
BLOCK_COMMENT : '/*' .*? '*/' -> skip ;