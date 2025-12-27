.class public Main
.super java/lang/Object

.method public <init>()V
    aload_0
    invokespecial java/lang/Object/<init>()V
    return
.end method

.method public static main([Ljava/lang/String;)V
    .limit stack 200
    .limit locals 200
    ldc "Hello World"
    astore 1
    ldc "lo"
    astore 2
    iconst_0
    istore 3
    aload 1
    ldc 2
    invokevirtual java/lang/String/charAt(I)C
    istore 3
    getstatic java/lang/System/out Ljava/io/PrintStream;
    iload 3
    invokevirtual java/io/PrintStream/println(C)V
    aload 1
    ldc "!!!"
    invokevirtual java/lang/String/concat(Ljava/lang/String;)Ljava/lang/String;
    astore 4
    getstatic java/lang/System/out Ljava/io/PrintStream;
    aload 4
    invokevirtual java/io/PrintStream/println(Ljava/lang/String;)V
    ldc "abc"
    ldc 3
    invokevirtual java/lang/String/repeat(I)Ljava/lang/String;
    astore 5
    getstatic java/lang/System/out Ljava/io/PrintStream;
    aload 5
    invokevirtual java/io/PrintStream/println(Ljava/lang/String;)V
    aload 1
    invokevirtual java/lang/String/length()I
    aload 2
    invokevirtual java/lang/String/length()I
    idiv
    istore 6
    getstatic java/lang/System/out Ljava/io/PrintStream;
    iload 6
    invokevirtual java/io/PrintStream/println(I)V
    aload 1
    aload 2
    ldc ""
    invokevirtual java/lang/String/replace(Ljava/lang/CharSequence;Ljava/lang/CharSequence;)Ljava/lang/String;
    astore 7
    getstatic java/lang/System/out Ljava/io/PrintStream;
    aload 7
    invokevirtual java/io/PrintStream/println(Ljava/lang/String;)V
    return
.end method