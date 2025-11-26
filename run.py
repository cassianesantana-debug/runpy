class Produto:
    def __init__(self, codigo, nome, preco):
        self.codigo = codigo
        self.nome = nome
        self.preco = preco

    def __eq__(self, outro):
        if isinstance(outro, Produto):
            return self.codigo == outro.codigo
        return False


# criar objetos
p1 = Produto(1, "Café", 10.00)
p2 = Produto(1, "Café Premium", 15.00)
p3 = Produto(2, "Leite", 6.00)

# comparações
print(p1 == p2)  # True  → mesmo código
print(p1 == p3)  # False → códigos diferentes

print(id(p1), id(p2))  # ids diferentes (são objetos distintos)
print(p1 is p2)        # False → "is" compara identidade, não valor
