"""Módulo `conta`.

Contém a classe `Conta`, criada para fins didáticos. A classe implementa
operações básicas de conta (depósito, saque) e muitos métodos especiais
do Python para demonstrar comportamento (representação, comparações,
operações aritméticas, contexto, cópia, hashing, etc.).
"""


class Conta:
    """Representa uma conta simples com titular e saldo.

    Exemplos de uso:
        c = Conta('Alice', 100.0)
        c.depositar(50)
        c.sacar(20)

    A classe implementa diversos métodos especiais para demonstração,
    incluindo operações aritméticas que retornam novas instâncias de
    `Conta` com saldo resultante.
    """

    def __init__(self, titular, saldo=0):
        """Inicializa a conta.

        Args:
            titular (str): Nome do titular da conta.
            saldo (float|int, optional): Saldo inicial. Default 0.
        """
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):
        """Deposita um valor positivo no saldo.

        Imprime uma mensagem de confirmação. Não lança exceções neste exemplo.
        """
        if valor > 0:
            self.saldo += valor
            print(f"Depósito de R${valor:.2f} realizado com sucesso.")
        else:
            print("Valor de depósito deve ser positivo.")

    def sacar(self, valor):
        """Tenta sacar um valor do saldo, com validação.

        Mostra mensagem de erro em caso de valor inválido ou saldo insuficiente.
        """
        if valor > 0:
            if self.saldo >= valor:
                self.saldo -= valor
                print(f"Saque de R${valor:.2f} realizado com sucesso.")
            else:
                print("Saldo insuficiente para realizar o saque.")
        else:
            print("Valor de saque deve ser positivo.")

    def __get__(self, instance, owner):
        """Implementação simples de descriptor: retorna o saldo.

        Usado quando `Conta` for atribuído como atributo de classe para
        demonstrar protocolo de descriptor.
        """
        return self.saldo
    
    def __set__(self, instance, value):
        """Define o saldo via descriptor, validando não-negatividade."""
        if value >= 0:
            self.saldo = value
        else:
            print("Saldo não pode ser negativo.")

    def __str__(self):
        """Retorna uma string legível para exibição do objeto."""
        return f"Conta do titular: {self.titular}, Saldo: R${self.saldo:.2f}"
    
    def __repr__(self):
        """Retorna uma representação não ambígua do objeto para debugging."""
        return f"Conta(titular='{self.titular}', saldo={self.saldo})"
    
    def __eq__(self, other):
        """Verifica igualdade por titular e saldo."""
        if isinstance(other, Conta):
            return self.titular == other.titular and self.saldo == other.saldo
        return False
    
    def __lt__(self, other):
        if isinstance(other, Conta):
            return self.saldo < other.saldo
        return NotImplemented
    
    def __le__(self, other):
        if isinstance(other, Conta):
            return self.saldo <= other.saldo
        return NotImplemented
    
    def __gt__(self, other):
        if isinstance(other, Conta):
            return self.saldo > other.saldo
        return NotImplemented
    
    def __ge__(self, other):
        if isinstance(other, Conta):
            return self.saldo >= other.saldo
        return NotImplemented
    
    def __ne__(self, other):
        if isinstance(other, Conta):
            return not self.__eq__(other)
        return NotImplemented
    
    def __add__(self, other):
        """Soma dois objetos `Conta` retornando uma nova `Conta`.

        O titular resultante é a concatenação dos titulares.
        """
        if isinstance(other, Conta):
            return Conta(titular=f"{self.titular} & {other.titular}", saldo=self.saldo + other.saldo)
        return NotImplemented
    
    def __sub__(self, other):
        """Subtrai o saldo de outra `Conta` retornando uma nova `Conta`."""
        if isinstance(other, Conta):
            return Conta(titular=f"{self.titular} - {other.titular}", saldo=self.saldo - other.saldo)
        return NotImplemented
    
    def __mul__(self, other):
        """Multiplica o saldo por um escalar retornando nova `Conta`."""
        if isinstance(other, (int, float)):
            return Conta(titular=self.titular, saldo=self.saldo * other)
        return NotImplemented
    
    def __truediv__(self, other):
        """Divide o saldo por um escalar (true division).

        Em caso de divisão por zero a operação é ignorada com mensagem.
        """
        if isinstance(other, (int, float)):
            if other != 0:
                return Conta(titular=self.titular, saldo=self.saldo / other)
            else:
                print("Divisão por zero não é permitida.")
                return NotImplemented
        return NotImplemented
    
    def __floordiv__(self, other):
        """Divisão inteira do saldo por um escalar."""
        if isinstance(other, (int, float)):
            if other != 0:
                return Conta(titular=self.titular, saldo=self.saldo // other)
            else:
                print("Divisão por zero não é permitida.")
                return NotImplemented
        return NotImplemented
    
    def __mod__(self, other):
        """Resto da divisão do saldo por um escalar."""
        if isinstance(other, (int, float)):
            if other != 0:
                return Conta(titular=self.titular, saldo=self.saldo % other)
            else:
                print("Divisão por zero não é permitida.")
                return NotImplemented
        return NotImplemented
    
    def __pow__(self, other):
        """Eleva o saldo a uma potência (escalar)."""
        if isinstance(other, (int, float)):
            return Conta(titular=self.titular, saldo=self.saldo ** other)
        return NotImplemented
    
    def __neg__(self):
        """Retorna uma nova Conta com saldo negativo (unário -)."""
        return Conta(titular=self.titular, saldo=-self.saldo)
    
    def __pos__(self):
        """Retorna uma nova Conta com saldo positivo (unário +)."""
        return Conta(titular=self.titular, saldo=+self.saldo)
    
    def __abs__(self):
        """Retorna nova Conta com valor absoluto do saldo."""
        return Conta(titular=self.titular, saldo=abs(self.saldo))
    
    def __round__(self, n=None):
        """Arredonda o saldo e retorna nova Conta."""
        return Conta(titular=self.titular, saldo=round(self.saldo, n))
    
    def __floor__(self):
        import math
        """Aplica floor ao saldo e retorna nova Conta."""
        return Conta(titular=self.titular, saldo=math.floor(self.saldo))
    
    def __ceil__(self):
        import math
        """Aplica ceil ao saldo e retorna nova Conta."""
        return Conta(titular=self.titular, saldo=math.ceil(self.saldo))
    
    def __trunc__(self):
        import math
        """Trunca o saldo e retorna nova Conta."""
        return Conta(titular=self.titular, saldo=math.trunc(self.saldo))
    
    def __index__(self):
        """Permite usar a conta em contextos que requerem índice (int)."""
        return int(self.saldo)
    
    def __bool__(self):
        """Uma conta é truthy quando saldo > 0."""
        return self.saldo > 0
    
    def __len__(self):
        """Retorna o comprimento (número de caracteres) do titular."""
        return len(self.titular)
    
    def __contains__(self, item):
        """Permite `item in conta` verificando se está no nome do titular."""
        return item in self.titular
    
    def __iter__(self):
        """Iterador que retorna `(titular, saldo)` como tupla iterável."""
        return iter((self.titular, self.saldo))
    
    def __next__(self):
        """Implementação mínima para compatibilidade com iterator protocol."""
        raise StopIteration
    
    def __call__(self, *args, **kwargs):
        """Permite chamar a instância como função para debug/ilustração."""
        print(f"Conta chamada com argumentos: {args} e {kwargs}")

    def __enter__(self):
        """Entrando no contexto (com `with`) — retorna `self`."""
        print("Entrando no contexto da conta.")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Ao sair do contexto, imprime mensagem e suprime exceções.

        Retorna True para suprimir exceções (este é um comportamento
        intencional para fins didáticos).
        """
        print("Saindo do contexto da conta.")
        if exc_type:
            print(f"Ocorreu uma exceção: {exc_val}")
        return True  # Suprime a exceção, se houver
    
    def __copy__(self):
        """Retorna uma cópia superficial da conta."""
        return Conta(titular=self.titular, saldo=self.saldo)
    
    def __deepcopy__(self, memo):
        """Retorna uma cópia profunda da conta usando `deepcopy`."""
        from copy import deepcopy
        return Conta(titular=deepcopy(self.titular, memo), saldo=deepcopy(self.saldo, memo))
    
    def __hash__(self):
        """Hash baseado em (titular, saldo) — permite uso em sets/dicts."""
        return hash((self.titular, self.saldo))
    
    def __format__(self, format_spec):
        """Formatação customizada ao usar `format(conta, ...)`."""
        return f"Conta do titular: {self.titular}, Saldo: R${self.saldo:.2f}"
    
    def __sizeof__(self):
        """Retorna um tamanho aproximado do objeto em bytes."""
        return super().__sizeof__() + len(self.titular) + 8  # Aproximado para o saldo (float)
    
    def __getattr__(self, name):
        """Chamado quando atributo não é encontrado — imprime aviso e retorna None."""
        print(f"Atributo '{name}' não encontrado.")
        return None
    
    def __setattr__(self, name, value):
        """Intercepta atribuições para validar o `saldo` (não-negativo).

        Observação: esta implementação apenas imprime mensagem ao tentar
        atribuir saldo negativo e não aplica a alteração.
        """
        if name == 'saldo' and value < 0:
            print("Saldo não pode ser negativo.")
        else:
            super().__setattr__(name, value)

    def __delattr__(self, name):
        """Deleta um atributo e loga a operação."""
        print(f"Removendo atributo '{name}'")
        super().__delattr__(name)

if __name__ == "__main__":
    pass
