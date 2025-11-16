class Carro:
    def __init__(self, marca, modelo, ano, valor):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self.valor = valor

    def __str__(self):
        return f"MARCA: {self.marca} | MODELO: {self.modelo} | ANO: {self.ano} | VALOR R$ {self.valor}"


carro1 = Carro("NISSAN", "KICKS", '2025', '120000')
carro2 = Carro("VOLKSWAGEN", "POLO", '2024', '102000')
carro3 = Carro("HYUNDAY", "CRETA", '2025', '150000')


def loja():
    print("//////////LOJA DE CARROS///////////")
    print(f"1- {carro1}")
    print(f"2- {carro2}")
    print(f"3- {carro3}")
while True:
    try:
        escolha = int(input("ESCOLHA UM CARRO: "))

        if escolha == 1:
            print(f"{carro1}")
        elif escolha == 2:
            print(f"{carro2}")
        elif escolha == 3:
            print(f"{carro3}")
        elif escolha == 4:
            print("SAINDO..")
            break
        else:
            print("DIGITE UM NÚMERO VÁLIDO (1/2/3).")
    except ValueError:
        print("LETRAS OU SÍMBOLOS NÃO SÃO ACEITOS. DIGITE UM NÚMERO VÁLIDO (1/2/3).")
loja()
