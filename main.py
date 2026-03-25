"""Script demonstrativo para a classe `Conta`.

Este arquivo contém várias funções que ilustram o uso da classe `Conta`
definida em `conta.py`. Cada função imprime uma seção explicativa e
exemplos de operações (depósito, saque, comparações, aritmética, etc.).
"""

from copy import copy, deepcopy
import math

from conta import Conta


def section(title):
    """Imprime um cabeçalho de seção com o título fornecido."""
    print('\n' + '=' * 10 + f' {title} ' + '=' * 10)


def basic_operations():
    """Demonstra criação de conta, depósito e saque."""
    section('Criação e operações básicas')
    c = Conta('Alice', 100.0)
    print(c)  # __str__
    c.depositar(50)
    c.sacar(30)
    print('Saldo final:', c.saldo)


def comparisons_and_repr():
    """Mostra `repr` e operações de comparação entre contas."""
    section('Comparações e representação')
    a = Conta('A', 100)
    b = Conta('B', 200)
    print('repr(a):', repr(a))
    print('a == b?', a == b)
    print('a < b?', a < b)
    print('a <= b?', a <= b)
    print('a > b?', a > b)
    print('a >= b?', a >= b)
    print('a != b?', a != b)


def arithmetic():
    """Demonstra operadores aritméticos implementados na classe."""
    section('Operadores aritméticos')
    x = Conta('X', 120.5)
    y = Conta('Y', 79.25)
    print('x + y ->', x + y)
    print('x - y ->', x - y)
    print('x * 2 ->', x * 2)
    print('x / 2 ->', x.__truediv__(2))
    print('x // 3 ->', x.__floordiv__(3))
    print('x % 7 ->', x.__mod__(7))
    print('x ** 2 ->', x ** 2)


def unary_and_math():
    """Demonstra operadores unários, abs, round, floor, ceil e index."""
    section('Unários, abs, round, floor/ceil/trunc, index')
    # usar saldo positivo para evitar comportamento de __setattr__ que bloqueia saldo negativo
    c = Conta('Marco', 45.7)
    # Mostra a conta original para referência
    print(c)
    # +c geralmente cria uma nova Conta com mesmo saldo (positivo)
    print('+c ->', +c)
    # -c tenta criar uma Conta com saldo negativo; a implementação atual de
    # __setattr__ bloqueia atribuições de saldo negativo, então mostramos
    # o comportamento dentro de um try/except para aprendizado.
    try:
        print('-c ->', -c)
    except Exception as e:
        print('Ao tentar -c ocorreu:', repr(e))
        print('Nota: __neg__ cria uma Conta com saldo negativo; a classe bloqueia essa atribuição.')
    print('abs(c) ->', abs(c))
    print('round(c,1) ->', round(c, 1))
    print('floor(c) ->', c.__floor__())
    print('ceil(c) ->', c.__ceil__())
    print('trunc(c) ->', c.__trunc__())
    print('index(c) ->', c.__index__())
    print('range(index) example:', list(range(c)))


def truthiness_and_lengths():
    """Mostra truthiness (bool), len e operador `in` aplicado à conta."""
    section('Truthiness, len e contains')
    c1 = Conta('Ana', 0)
    c2 = Conta('Pedro', 5)
    print('bool(c1):', bool(c1))
    print('bool(c2):', bool(c2))
    print('len(c2):', len(c2))
    print("'an' in c2?", 'an' in c2)


def iteration_and_unpacking():
    """Exibe iteração e desempacotamento da conta em `(titular, saldo)`."""
    section('Iteração e desempacotamento')
    c = Conta('João', 33.3)
    it = iter(c)
    print('iter(c) -> next:', next(it), next(it))
    titular, saldo = c
    print('Desempacotado:', titular, saldo)


def call_and_context_manager():
    """Demonstra o uso de `__call__` e do gerenciador de contexto (`with`)."""
    section('Chamada e gerenciador de contexto')
    c = Conta('Contexto', 10)
    c('arg1', teste=123)
    print('Entrando no with — exceção será suprimida por __exit__')
    with Conta('WithUser', 5) as w:
        print('Dentro do with:', w)
        raise ValueError('Erro que será suprimido')
    print('Continua após with — exceção suprimida')


def copy_and_hash():
    """Mostra cópia rasa, cópia profunda e hashing da conta."""
    section('Copy, deepcopy e hash')
    c = Conta('Clara', 88)
    c_shallow = copy(c)
    c_deep = deepcopy(c)
    print('original, shallow, deep ->', c, c_shallow, c_deep)
    print('hash(c):', hash(c))


def format_and_size():
    """Demonstra `format` customizado e `__sizeof__` aproximado."""
    section('Format e sizeof')
    c = Conta('Formato', 12.34)
    print('format(c):', format(c, ''))
    print('c.__sizeof__():', c.__sizeof__())


def getattr_setattr_delattr():
    """Testa comportamento de `__getattr__`, `__setattr__` e `__delattr__`."""
    section('__getattr__, __setattr__ e __delattr__')
    c = Conta('Teste', 20)
    print('Acessando atributo inexistente ->', c.inexistente)
    print('Tentando setar saldo negativo (vai mostrar mensagem e não setar)')
    c.saldo = -100
    print('Saldo após tentativa negativa:', c.saldo)
    print('Setando saldo positivo:')
    c.saldo = 200
    print('Saldo agora:', c.saldo)
    print('Deletando atributo titular:')
    del c.titular
    print('Acessando titular após remoção (dispara __getattr__):', getattr(c, 'titular'))


def descriptor_demo():
    """Demonstra uso de `Conta` como descriptor de classe (didático)."""
    section('Uso simples como descriptor (exemplo didático)')
    class Banco:
        # Conta usada como descriptor no nível de classe
        conta = Conta('BancoDescriptor', 500)

    b = Banco()
    # Ao acessar b.conta, Conta.__get__ é chamado — retorna o saldo do descriptor
    print('b.conta (via descriptor __get__):', b.conta)


def main():
    """Executa as demos de forma sequencial."""
    basic_operations()
    comparisons_and_repr()
    arithmetic()
    unary_and_math()
    truthiness_and_lengths()
    iteration_and_unpacking()
    call_and_context_manager()
    copy_and_hash()
    format_and_size()
    getattr_setattr_delattr()
    descriptor_demo()


if __name__ == '__main__':
    main()
