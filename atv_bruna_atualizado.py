
import time


class ItemCardapio:
    def __init__(self, nome: str, preco: float):
        self.nome = nome
        self.preco = preco

    def exibir_detalhes(self) -> str:
        return f"{self.nome:<30} R$ {self.preco:>6.2f}"


class Pastel(ItemCardapio):
    def __init__(self, recheio: str, preco: float):
        super().__init__(f"Pastel de {recheio}", preco)


class Pamonha(ItemCardapio):
    def __init__(self, sabor: str, preco: float):
        super().__init__(f"Pamonha {sabor}", preco)


class Tapioca(ItemCardapio):
    def __init__(self, sabor: str, preco: float):
        super().__init__(f"Tapioca de {sabor}", preco)


class Bebida(ItemCardapio):
    def __init__(self, nome: str, tamanho_ml: int, preco: float):
        super().__init__(f"{nome} ({tamanho_ml}ml)", preco)


class Atendimento:
    def calcular_taxa(self) -> float:
        return 0.0

    def descricao(self) -> str:
        return "Atendimento"


class Retirada(Atendimento):
    def calcular_taxa(self) -> float:
        return 0.0

    def descricao(self) -> str:
        return "Retirada no Balcão"


class Delivery(Atendimento):
    TAXA_ENTREGA = 5.0

    def __init__(self, endereco: str):
        self.endereco = endereco

    def calcular_taxa(self) -> float:
        return self.TAXA_ENTREGA

    def descricao(self) -> str:
        return f"Delivery | Endereço: {self.endereco}"


class ObservadorCliente:
    def atualizar(self, pedido) -> None:
        pass


class NotificacaoCliente(ObservadorCliente):
    def __init__(self, nome_cliente: str):
        self.nome_cliente = nome_cliente

    def atualizar(self, pedido) -> None:
        titulo = " ATUALIZAÇÃO DE STATUS "
        print("\n" + titulo.center(60, "-"))

        if pedido.status == "Em Preparo":
            print(f"Olá, {self.nome_cliente}! Seu pedido #{pedido.id_pedido} acabou de entrar em PREPARO.")
        elif pedido.status == "Pronto":
            if isinstance(pedido.atendimento, Delivery):
                print(f"Olá, {self.nome_cliente}! Seu pedido #{pedido.id_pedido} está PRONTO e saiu para entrega.")
            else:
                print(f"Olá, {self.nome_cliente}! Seu pedido #{pedido.id_pedido} está PRONTO. Pode retirar no balcão.")

        print("-" * 60)


class Pedido:
    __ultimo_id = 100

    def __init__(self, cliente: str, atendimento: Atendimento, forma_pagamento: str):
        Pedido.__ultimo_id += 1
        self.id_pedido = Pedido.__ultimo_id
        self.cliente = cliente
        self.atendimento = atendimento
        self.forma_pagamento = forma_pagamento
        self.itens: list[ItemCardapio] = []
        self.status = "Recebido"
        self._observador: ObservadorCliente | None = None

    def adicionar_item(self, item: ItemCardapio) -> None:
        self.itens.append(item)

    def calcular_subtotal(self) -> float:
        return sum(item.preco for item in self.itens)

    def calcular_total(self) -> float:
        return self.calcular_subtotal() + self.atendimento.calcular_taxa()

    def registrar_observador(self, observador: ObservadorCliente) -> None:
        self._observador = observador

    def notificar_observadores(self) -> None:
        if self._observador is not None:
            self._observador.atualizar(self)

    def alterar_status(self, novo_status: str) -> None:
        status_permitidos = ["Recebido", "Em Preparo", "Pronto"]

        if novo_status not in status_permitidos:
            print(f"[Aviso] Status inválido! Escolha entre: {', '.join(status_permitidos)}.")
            return

        self.status = novo_status
        self.notificar_observadores()


PASTEIS = {
    "1": ("Carne com Queijo", 12.0),
    "2": ("Frango com Catupiry", 12.0),
    "3": ("Presunto com Queijo", 12.0),
    "4": ("Carne Seca com Banana", 15.0),
}

PAMONHAS = {
    "1": ("Doce Simples", 10.0),
    "2": ("Salgada Simples", 10.0),
    "3": ("Pimenta e Jiló", 12.0),
    "4": ("Salgada com Linguiça", 15.0),
}

TAPOCAS = {
    "1": ("Queijo", 9.0),
    "2": ("Presunto e Queijo", 10.0),
    "3": ("Carne Seca com Banana", 12.0),
    "4": ("Frango com Catupiry", 12.0),
}

BEBIDAS = {
    "1": ("Refrigerante Lata", 330, 5.0),
    "2": ("Caldo de Cana", 500, 7.0),
    "3": ("Suco de Laranja", 500, 10.0),
}


def ler_opcao_valida(mensagem: str, opcoes_validas: list[str]) -> str:
    while True:
        opcao = input(mensagem).strip()

        if opcao in opcoes_validas:
            return opcao

        print(f"[Aviso] Opção inválida! Escolha entre: {', '.join(opcoes_validas)}.")


def ler_texto_obrigatorio(mensagem: str) -> str:
    while True:
        texto = input(mensagem).strip()

        if texto:
            return texto

        print("[Aviso] Este campo é obrigatório. Tente novamente.")


def ler_quantidade() -> int:
    while True:
        try:
            quantidade = int(input("Quantidade desejada: ").strip())

            if quantidade > 0:
                return quantidade

            print("[Aviso] A quantidade deve ser maior que zero.")
        except ValueError:
            print("[Aviso] Digite um número válido.")


def exibir_opcoes(titulo: str, opcoes: dict) -> None:
    print(f"\n-------------------- {titulo} --------------------\n")

    for codigo, dados in opcoes.items():
        if len(dados) == 2:
            nome, preco = dados
            print(f" [{codigo}] {nome} - R$ {preco:.2f}")
        else:
            nome, tamanho_ml, preco = dados
            print(f" [{codigo}] {nome} {tamanho_ml}ml - R$ {preco:.2f}")

    print(" [0] Voltar ao Menu Principal")
    print("-" * 60)


def menu_principal():
    print("=" * 60)
    print(" SISTEMA DE PEDIDOS ")
    print("=" * 60)

    pedido = None

    while True:
        print("\n-------------------- MENU PRINCIPAL --------------------")
        print(" [1] Pastel")
        print(" [2] Pamonha")
        print(" [3] Tapioca")
        print(" [4] Bebidas")
        print(" [0] Finalizar Seleção de Itens")
        print("-" * 60)

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            exibir_opcoes("OPÇÕES DE PASTEL", PASTEIS)
            sub_op = input("Escolha o sabor do pastel: ").strip()

            if sub_op == "0":
                continue

            if sub_op in PASTEIS:
                recheio, preco = PASTEIS[sub_op]
                quantidade = ler_quantidade()

                if pedido is None:
                    pedido = Pedido("", Retirada(), "")

                for _ in range(quantidade):
                    pedido.adicionar_item(Pastel(recheio, preco))

                print(f">> {quantidade}x Pastel de {recheio} adicionado(s) ao pedido!")
            else:
                print("[Aviso] Sabor inválido!")

        elif opcao == "2":
            exibir_opcoes("OPÇÕES DE PAMONHA", PAMONHAS)
            sub_op = input("Escolha a pamonha: ").strip()

            if sub_op == "0":
                continue

            if sub_op in PAMONHAS:
                sabor, preco = PAMONHAS[sub_op]
                quantidade = ler_quantidade()

                if pedido is None:
                    pedido = Pedido("", Retirada(), "")

                for _ in range(quantidade):
                    pedido.adicionar_item(Pamonha(sabor, preco))

                print(f">> {quantidade}x Pamonha {sabor} adicionada(s) ao pedido!")
            else:
                print("[Aviso] Opção inválida!")

        elif opcao == "3":
            exibir_opcoes("OPÇÕES DE TAPIOCA", TAPOCAS)
            sub_op = input("Escolha a tapioca: ").strip()

            if sub_op == "0":
                continue

            if sub_op in TAPOCAS:
                sabor, preco = TAPOCAS[sub_op]
                quantidade = ler_quantidade()

                if pedido is None:
                    pedido = Pedido("", Retirada(), "")

                for _ in range(quantidade):
                    pedido.adicionar_item(Tapioca(sabor, preco))

                print(f">> {quantidade}x Tapioca de {sabor} adicionada(s) ao pedido!")
            else:
                print("[Aviso] Opção inválida!")

        elif opcao == "4":
            exibir_opcoes("OPÇÕES DE BEBIDAS", BEBIDAS)
            sub_op = input("Escolha a bebida: ").strip()

            if sub_op == "0":
                continue

            if sub_op in BEBIDAS:
                nome, tamanho_ml, preco = BEBIDAS[sub_op]
                quantidade = ler_quantidade()

                if pedido is None:
                    pedido = Pedido("", Retirada(), "")

                for _ in range(quantidade):
                    pedido.adicionar_item(Bebida(nome, tamanho_ml, preco))

                print(f">> {quantidade}x {nome} ({tamanho_ml}ml) adicionada(s) ao pedido!")
            else:
                print("[Aviso] Opção inválida!")

        elif opcao == "0":
            if pedido is None or not pedido.itens:
                print("[Aviso] Seu pedido está vazio! Escolha pelo menos um item.")
            else:
                break

        else:
            print("[Aviso] Opção inválida!")

    print("\n" + "=" * 60)
    print(" DADOS DO CLIENTE E ENTREGA ")
    print("=" * 60)

    pedido.cliente = ler_texto_obrigatorio("Nome do Cliente: ")

    print("\nTipo de Atendimento:")
    print(" [1] Retirada no Balcão")
    print(" [2] Delivery")

    tipo_in = ler_opcao_valida("Escolha (1 ou 2): ", ["1", "2"])

    if tipo_in == "1":
        pedido.atendimento = Retirada()
    else:
        endereco = ler_texto_obrigatorio("Endereço completo para entrega: ")
        pedido.atendimento = Delivery(endereco)

    print("\n" + "=" * 60)
    print(" FORMA DE PAGAMENTO ")
    print("=" * 60)
    print(" [1] Pix")
    print(" [2] Cartão de Crédito / Débito")
    print(" [3] Dinheiro")

    pag_in = ler_opcao_valida("Escolha a forma de pagamento: ", ["1", "2", "3"])

    opcoes_pagamento = {
        "1": "Pix",
        "2": "Cartão de Crédito/Débito",
        "3": "Dinheiro"
    }

    pedido.forma_pagamento = opcoes_pagamento[pag_in]

    print("\n" + "=" * 60)
    print(f" RESUMO DO PEDIDO #{pedido.id_pedido} ")
    print("=" * 60)
    print(f"Cliente: {pedido.cliente}")
    print(f"Atendimento: {pedido.atendimento.descricao()}")
    print(f"Pagamento: {pedido.forma_pagamento}")
    print("-" * 60)
    print("Itens do Pedido:")

    for item in pedido.itens:
        print(f" - {item.exibir_detalhes()}")

    print("-" * 60)
    print(f"Subtotal dos itens: R$ {pedido.calcular_subtotal():.2f}")
    print(f"Taxa de atendimento: R$ {pedido.atendimento.calcular_taxa():.2f}")
    print(f"TOTAL DO PEDIDO: R$ {pedido.calcular_total():.2f}")
    print(f"Status Inicial: RECEBIDO")
    print("=" * 60)

    notificacao = NotificacaoCliente(pedido.cliente)
    pedido.registrar_observador(notificacao)

    print("\nEnviando pedido para a cozinha...")
    time.sleep(10)
    pedido.alterar_status("Em Preparo")

    print("\nCozinha preparando o pedido...")
    time.sleep(10)
    pedido.alterar_status("Pronto")


if __name__ == "__main__":
    menu_principal()