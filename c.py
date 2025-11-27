# ===============================
#  SIMULADOR DE CONCESSIONÁRIA
# ===============================

# CADASTRO

cliente = {
    
    "nome": input("Digite seu nome: "),
    "email": input("Digite seu e-mail: "),
    "saldo": float(input("Digite seu saldo inicial (R$): "))
}


# ESTOQUE INICIAL

carros_para_venda = [
    {
        "marca": "Toyota",
        "modelo": "Corolla",
        "ano": 2022,
        "versao": "2.0 Dynamic Force",
        "cor": "Prata",
        "km": 15000,
        "cambio": "Automático",
        "combustivel": "Flex",
        "portas": 4,
        "motor": "2.0",
        "placa": "ABC-1D23",
        "renavan": "12345678901",
        "numero_chassi": "9BR123456CD789012",
        "fipe": {"codigo": "002114-6", "valor_fipe": 130000, "mes_referencia": "novembro/2025"},
        "valor_venda": 125000
    },
    {
        "marca": "Honda",
        "modelo": "Civic",
        "ano": 2021,
        "versao": "2.0 EX",
        "cor": "Preto",
        "km": 22000,
        "cambio": "Automático",
        "combustivel": "Flex",
        "portas": 4,
        "motor": "2.0",
        "placa": "DEF-2E45",
        "renavan": "23456789012",
        "numero_chassi": "9HG234567GH890123",
        "fipe": {"codigo": "003004-1", "valor_fipe": 125000, "mes_referencia": "novembro/2025"},
        "valor_venda": 119000
    },
    {
        "marca": "Volkswagen",
        "modelo": "Golf",
        "ano": 2019,
        "versao": "1.4 TSI Highline",
        "cor": "Branco",
        "km": 42000,
        "cambio": "Automático",
        "combustivel": "Flex",
        "portas": 4,
        "motor": "1.4",
        "placa": "GHI-3F67",
        "renavan": "34567890123",
        "numero_chassi": "9BW345678JK901234",
        "fipe": {"codigo": "005456-7", "valor_fipe": 110000, "mes_referencia": "novembro/2025"},
        "valor_venda": 104000
    },
    {
        "marca": "Ford",
        "modelo": "Mustang",
        "ano": 2020,
        "versao": "5.0 V8 GT",
        "cor": "Vermelho",
        "km": 18000,
        "cambio": "Automático",
        "combustivel": "Gasolina",
        "portas": 2,
        "motor": "5.0",
        "placa": "JKL-4G89",
        "renavan": "45678901234",
        "numero_chassi": "1FA456789LM012345",
        "fipe": {"codigo": "008001-2", "valor_fipe": 410000, "mes_referencia": "novembro/2025"},
        "valor_venda": 395000
    },
    {
        "marca": "Chevrolet",
        "modelo": "Onix",
        "ano": 2023,
        "versao": "1.0 Turbo Premier",
        "cor": "Azul",
        "km": 8000,
        "cambio": "Automático",
        "combustivel": "Flex",
        "portas": 4,
        "motor": "1.0 Turbo",
        "placa": "MNO-5H10",
        "renavan": "56789012345",
        "numero_chassi": "9BG567890MN123456",
        "fipe": {"codigo": "004432-0", "valor_fipe": 99000, "mes_referencia": "novembro/2025"},
        "valor_venda": 96000
    }
]


carros_para_aluguel = [
        {
        "marca": "Toyota",
        "modelo": "Corolla",
        "ano": 2022,
        "versao": "2.0 Dynamic Force",
        "cor": "Prata",
        "km": 15000,
        "cambio": "Automático",
        "combustivel": "Flex",
        "portas": 4,
        "motor": "2.0",
        "placa": "ABC-1D23",
        "renavan": "12345678901",
        "numero_chassi": "9BR123456CD789012",
        "fipe": {"codigo": "002114-6", "valor_fipe": 130000, "mes_referencia": "novembro/2025"},
        "valor_venda": 125000
    },
    {
        "marca": "Honda",
        "modelo": "Civic",
        "ano": 2021,
        "versao": "2.0 EX",
        "cor": "Preto",
        "km": 22000,
        "cambio": "Automático",
        "combustivel": "Flex",
        "portas": 4,
        "motor": "2.0",
        "placa": "DEF-2E45",
        "renavan": "23456789012",
        "numero_chassi": "9HG234567GH890123",
        "fipe": {"codigo": "003004-1", "valor_fipe": 125000, "mes_referencia": "novembro/2025"},
        "valor_venda": 119000
    },
    {
        "marca": "Volkswagen",
        "modelo": "Golf",
        "ano": 2019,
        "versao": "1.4 TSI Highline",
        "cor": "Branco",
        "km": 42000,
        "cambio": "Automático",
        "combustivel": "Flex",
        "portas": 4,
        "motor": "1.4",
        "placa": "GHI-3F67",
        "renavan": "34567890123",
        "numero_chassi": "9BW345678JK901234",
        "fipe": {"codigo": "005456-7", "valor_fipe": 110000, "mes_referencia": "novembro/2025"},
        "valor_venda": 104000
    },
    {
        "marca": "Ford",
        "modelo": "Mustang",
        "ano": 2020,
        "versao": "5.0 V8 GT",
        "cor": "Vermelho",
        "km": 18000,
        "cambio": "Automático",
        "combustivel": "Gasolina",
        "portas": 2,
        "motor": "5.0",
        "placa": "JKL-4G89",
        "renavan": "45678901234",
        "numero_chassi": "1FA456789LM012345",
        "fipe": {"codigo": "008001-2", "valor_fipe": 410000, "mes_referencia": "novembro/2025"},
        "valor_venda": 395000
    },
    {
        "marca": "Chevrolet",
        "modelo": "Onix",
        "ano": 2023,
        "versao": "1.0 Turbo Premier",
        "cor": "Azul",
        "km": 8000,
        "cambio": "Automático",
        "combustivel": "Flex",
        "portas": 4,
        "motor": "1.0 Turbo",
        "placa": "MNO-5H10",
        "renavan": "56789012345",
        "numero_chassi": "9BG567890MN123456",
        "fipe": {"codigo": "004432-0", "valor_fipe": 99000, "mes_referencia": "novembro/2025"},
        "valor_venda": 96000
    }
]



# MENU

def menu():
    print("\n===== CONCESSIONARIA DO JUAN =====")
    print("1 - Vender carro pra a concessionária")
    print("2 - Comprar carro da concessionária")
    print("3 - Alugar carro")
    print("4 - Ver saldo")
    print("5 - Listar carros disponíveis")
    print("0 - Sair")



# VENDER CARRO (CLIENTE PRA CONCESSIONÁRIA)

def vender_carro():
    print("\n--- VENDA DE CARRO ---")

    marca = input("Marca: ")
    modelo = input("Modelo: ")
    ano = int(input("Ano: "))
    valor_fipe = float(input("Valor FIPE (R$): "))

    # A concessionária paga 12% da FIPE
    proposta = valor_fipe * 0.88

    print(f"\nProposta da concessionária: R$ {proposta:.2f}")

    confirmacao = input("Deseja vender o carro? (s/n): ").lower()

    if confirmacao == "s":
        cliente["saldo"] += proposta

        novo_carro = {
            "marca": marca,
            "modelo": modelo,
            "ano": ano,
            "fipe": {"valor_fipe": valor_fipe},
            "valor_venda": valor_fipe
        }

        carros_para_venda.append(novo_carro)
        print("Carro vendido com sucesso!")
    else:
        print("Venda cancelada.")



# COMPRAR CARRO 

def comprar_carro():
    print("\n--- COMPRA DE CARRO ---")

    if not carros_para_venda:
        print("Não há carros disponíveis.")
        return

    # Lista carros
    for i, carro in enumerate(carros_para_venda):
        print(f"{i+1} - {carro['marca']} {carro['modelo']} {carro['ano']} - R$ {carro['valor_venda']:.2f}")

    escolha = int(input("Escolha o número do carro: ")) - 1

    if escolha < 0 or escolha >= len(carros_para_venda):
        print("Opção inválida.")
        return

    carro = carros_para_venda[escolha]
    valor = carro["valor_venda"]

    print(f"Preço: R$ {valor:.2f}")

    if cliente["saldo"] < valor:
        print("Saldo insuficiente.")
        return

    confirmacao = input("Confirmar compra? (s/n): ").lower()

    if confirmacao == "s":
        cliente["saldo"] -= valor
        carros_para_venda.pop(escolha)
        print(f"Você comprou um {carro['marca']} {carro['modelo']}!")
    else:
        print("Compra cancelada.")



# ALUGAR CARRO

def alugar_carro():
    print("\n--- ALUGUEL DE CARRO ---")

    if not carros_para_aluguel:
        print("Nenhum carro disponível para aluguel.")
        return

    for i, carro in enumerate(carros_para_aluguel):
        print(f"{i+1} - {carro['marca']} {carro['modelo']} - R$ 77/dia")

    escolha = int(input("Escolha o número do carro: ")) - 1

    if escolha < 0 or escolha >= len(carros_para_aluguel):
        print("Opção inválida.")
        return

    dias = int(input("Por quantos dias deseja alugar? "))
    valor_total = dias * 77

    print(f"Valor total: R$ {valor_total:.2f}")

    if cliente["saldo"] < valor_total:
        print("Saldo insuficiente.")
        return

    confirmacao = input("Confirmar aluguel? (s/n): ")

    if confirmacao == "s":
        cliente["saldo"] -= valor_total
        carro = carros_para_aluguel.pop(escolha)
        print(f"Você alugou um {carro['marca']} {carro['modelo']}!")
    else:
        print("Aluguel cancelado.")



# LISTA CARROS

def listar_carros():
    print("\n--- CARROS DISPONÍVEIS PARA VENDA ---")
    if not carros_para_venda:
        print("Nenhum carro disponível.")
    else:
        for carro in carros_para_venda:
            print(f"{carro['marca']} {carro['modelo']} {carro['ano']} - R$ {carro['valor_venda']:.2f}")



# LOOP

while True:
    menu()
    opcao = input("Escolha uma opção: ")

    match opcao:
        case "1":
            vender_carro()
        case "2":
            comprar_carro()
        case "3":
            alugar_carro()
        case "4":
            print(f"\nSaldo atual: R$ {cliente['saldo']:.2f}")
        case "5":
            listar_carros()
        case "0":
            print("Saindo... Até logo!")
            break
        case _:
            print("Opção inválida.")
