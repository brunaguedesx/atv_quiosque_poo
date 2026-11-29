# Sistema de Pedidos de um Quiosque

## Objetivo do projeto

Este projeto simula um sistema simples de pedidos de um quiosque.

O cliente pode escolher itens do cardápio, como pastel, pamonha, tapioca e bebidas, informar a quantidade desejada e finalizar o pedido.

Depois, o sistema solicita:

- Nome do cliente
- Tipo de atendimento: retirada no balcão ou delivery
- Endereço, apenas quando o cliente escolher delivery
- Forma de pagamento

Ao finalizar, o sistema mostra um resumo do pedido, calcula o subtotal, a taxa de atendimento e o valor total.

Também é possível acompanhar o status do pedido. Quando o pedido entra em preparo ou fica pronto, o cliente recebe uma mensagem de atualização.

## Estrutura do projeto

O projeto está organizado nas seguintes classes:

| Classe | Responsabilidade |
|---|---|
| `ItemCardapio` | Classe mãe que representa um item do cardápio |
| `Pastel` | Representa um pastel |
| `Pamonha` | Representa uma pamonha |
| `Tapioca` | Representa uma tapioca |
| `Bebida` | Representa uma bebida |
| `Atendimento` | Classe mãe que representa o tipo de atendimento |
| `Retirada` | Representa a retirada no balcão |
| `Delivery` | Representa o atendimento por entrega |
| `ObservadorCliente` | Classe base do padrão Observer |
| `NotificacaoCliente` | Observador que avisa o cliente sobre o status do pedido |
| `Pedido` | Representa o pedido do cliente |

## Conceitos de POO utilizados

### 1. Herança

A herança foi utilizada em duas partes do projeto.

A primeira é na classe `ItemCardapio`, que é a classe mãe dos itens vendidos.

```python
class ItemCardapio:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco
```

As classes `Pastel`, `Pamonha`, `Tapioca` e `Bebida` herdam dessa classe:

```python
class Pastel(ItemCardapio):
class Pamonha(ItemCardapio):
class Tapioca(ItemCardapio):
class Bebida(ItemCardapio):
```

Isso evita repetir os atributos `nome` e `preco` em cada classe filha.

A segunda herança está nas classes de atendimento:

```python
class Atendimento:
class Retirada(Atendimento):
class Delivery(Atendimento):
```

`Retirada` e `Delivery` herdam de `Atendimento`, mas implementam a taxa de forma diferente.

### 2. Polimorfismo

O polimorfismo está nas classes `Retirada` e `Delivery`.

As duas classes herdam de `Atendimento` e possuem o mesmo método:

```python
calcular_taxa()
```

Porém, cada uma retorna um valor diferente:

| Classe | Método | Resultado |
|---|---|---:|
| `Retirada` | `calcular_taxa()` | `0.0` |
| `Delivery` | `calcular_taxa()` | `5.0` |

No `Pedido`, o código chama sempre o mesmo método:

```python
self.atendimento.calcular_taxa()
```

O Python decide automaticamente qual método executar, dependendo do tipo de atendimento escolhido.

Isso é polimorfismo porque a mesma chamada de método produz comportamentos diferentes conforme o objeto.

### 3. Agregação

A agregação está entre a classe `Pedido` e a classe `ItemCardapio`.

O `Pedido` possui uma lista de itens:

```python
self.itens: list[ItemCardapio] = []
```

Quando o cliente escolhe um item, ele é adicionado ao pedido:

```python
def adicionar_item(self, item):
    self.itens.append(item)
```

Assim, um pedido pode conter vários itens do cardápio.

## Design Pattern: Observer

O padrão de projeto utilizado foi o **Observer**.

O Observer é um padrão em que um objeto principal, chamado de **Subject**, avisa automaticamente outros objetos, chamados de **Observers**, quando algo importante acontece.

Neste projeto:

- O `Pedido` é o **Subject**, porque é ele que muda de status.
- O `ObservadorCliente` é a classe base do observador.
- O `NotificacaoCliente` é o **Observer concreto**, porque recebe o aviso e mostra a mensagem ao cliente.

### Como o Observer funciona

Primeiro, o cliente finaliza o pedido.

Depois, o sistema cria e registra a notificação:

```python
notificacao = NotificacaoCliente(pedido.cliente)
pedido.registrar_observador(notificacao)
```

Quando o status do pedido muda:

```python
pedido.alterar_status("Em Preparo")
```

O método `alterar_status()` faz duas coisas:

```python
def alterar_status(self, novo_status):
    self.status = novo_status
    self.notificar_observadores()
```

Primeiro, ele atualiza o status do pedido.

Depois, ele chama `notificar_observadores()`, que avisa todos os observadores registrados.

O observador recebe o aviso por meio do método:

```python
def atualizar(self, pedido):
```

E mostra uma mensagem para o cliente.

### Fluxo do Observer

```text
Cliente finaliza o pedido
            |
            v
NotificacaoCliente é criada
            |
            v
NotificacaoCliente é registrada no Pedido
            |
            v
Pedido.alterar_status("Em Preparo")
            |
            v
Pedido.notificar_observadores()
            |
            v
NotificacaoCliente.atualizar(pedido)
            |
            v
Mensagem aparece para o cliente
```

### Por que o Observer foi escolhido

O Observer foi escolhido porque o cliente precisa ser avisado quando o status do pedido muda.

Com esse padrão, o `Pedido` não precisa saber como a notificação será feita. Ele apenas avisa os observadores registrados.

Hoje, a notificação aparece no terminal. No futuro, seria possível criar outras formas de notificação, como e-mail, SMS ou notificação em aplicativo, sem precisar alterar a classe `Pedido`.

## Funcionamento do sistema

O funcionamento do sistema ocorre na seguinte ordem:

1. O programa mostra o menu principal.
2. O cliente escolhe um item do cardápio.
3. O cliente informa a quantidade desejada.
4. O item é adicionado ao pedido.
5. O cliente pode escolher mais itens.
6. O cliente digita `0` para finalizar a escolha de itens.
7. O sistema solicita o nome do cliente.
8. O cliente escolhe entre retirada no balcão ou delivery.
9. Se escolher delivery, o sistema solicita o endereço.
10. O cliente escolhe a forma de pagamento.
11. O sistema mostra o resumo do pedido.
12. O sistema calcula o subtotal, a taxa de atendimento e o total.
13. O pedido entra em preparo.
14. O pedido fica pronto.
15. O cliente recebe mensagens de atualização de status.

## Cálculo do pedido

O subtotal é calculado somando o preço de todos os itens:

```python
def calcular_subtotal(self):
    return sum(item.preco for item in self.itens)
```

O total é calculado somando o subtotal com a taxa de atendimento:

```python
def calcular_total(self):
    return self.calcular_subtotal() + self.atendimento.calcular_taxa()
```

Exemplo de pedido com delivery:

```text
Subtotal dos itens: R$ 26.00
Taxa de atendimento: R$ 5.00
TOTAL DO PEDIDO: R$ 31.00
```

Exemplo de pedido com retirada:

```text
Subtotal dos itens: R$ 26.00
Taxa de atendimento: R$ 0.00
TOTAL DO PEDIDO: R$ 26.00
```

## Validações implementadas

O sistema possui validações para evitar entradas inválidas.

| Validação | Regra |
|---|---|
| Nome do cliente | O campo não pode ficar vazio |
| Tipo de atendimento | Aceita apenas `1` ou `2` |
| Endereço | Obrigatório apenas para delivery |
| Forma de pagamento | Aceita apenas `1`, `2` ou `3` |
| Quantidade | Deve ser um número inteiro maior que zero |

## Geração automática do ID

Cada pedido recebe um ID automático.

A classe `Pedido` possui um contador:

```python
__ultimo_id = 100
```

Quando um novo pedido é criado, o contador aumenta em 1:

```python
Pedido.__ultimo_id += 1
self.id_pedido = Pedido.__ultimo_id
```

Assim, o primeiro pedido recebe o ID `101`, o segundo recebe `102`, e assim por diante.

## Relações entre as classes

| Relação | Tipo | Explicação |
|---|---|---|
| `Pastel`, `Pamonha`, `Tapioca` e `Bebida` herdam de `ItemCardapio` | Herança | As subclasses reaproveitam nome e preço |
| `Retirada` e `Delivery` herdam de `Atendimento` | Herança | As subclasses implementam a taxa de formas diferentes |
| `Pedido` possui `ItemCardapio` | Agregação | O pedido guarda os itens escolhidos |
| `Pedido` possui `Atendimento` | Associação | O pedido guarda o tipo de atendimento |
| `Pedido` notifica `ObservadorCliente` | Observer | O pedido avisa o observador quando o status muda |
| `NotificacaoCliente` herda de `ObservadorCliente` | Herança | A notificação é um tipo de observador |

## Justificativa da arquitetura

A arquitetura foi dividida em classes para separar as responsabilidades do sistema.

- A classe `ItemCardapio` cuida das informações dos produtos.
- A classe `Pedido` cuida do pedido do cliente.
- As classes `Retirada` e `Delivery` cuidam das regras de atendimento.
- A classe `NotificacaoCliente` cuida das mensagens enviadas ao cliente.

Essa separação deixa o código mais organizado e facilita futuras mudanças.

Por exemplo, se fosse necessário adicionar um novo tipo de item, como suco natural, seria possível criar uma nova classe que herda de `ItemCardapio`.

Se fosse necessário adicionar uma nova forma de atendimento, seria possível criar uma nova classe que herda de `Atendimento`.

Se fosse necessário enviar notificações por e-mail ou WhatsApp, seria possível criar um novo observador sem alterar a classe `Pedido`.