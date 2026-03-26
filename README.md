Projeto: Python Tricks - Conta
=================================

Descrição
--------
Exemplos didáticos em Python mostrando uma classe Conta com muitos métodos especiais (dunder methods) e um script `main.py` que demonstra seu uso.

Conteúdo
-------
- conta.py: Implementação da classe `Conta` com métodos como `depositar`, `sacar` e várias implementações de métodos especiais (`__str__`, comparações, aritmética, contexto, cópia, etc.).
- main.py: Script principal que demonstra as funcionalidades da classe `Conta` em várias seções.

Como usar
---------
1. Tenha Python 3.8+ instalado.
2. Execute o script principal:

```bash
python3 main.py
```

O script imprimirá demonstrações das operações sobre `Conta`.

Resumo da classe `Conta`
-----------------------
- `__init__(titular, saldo=0)`: cria uma conta com titular e saldo inicial.
- `depositar(valor)`, `sacar(valor)`: operações básicas para modificar o saldo (com validação).
- Métodos especiais: comparações, aritmética, transformações unárias, gerenciador de contexto (`with`), cópia, hashing, etc.

# Licença
[MIT License](./LICENSE) - veja o arquivo LICENSE para detalhes.
