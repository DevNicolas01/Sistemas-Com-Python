# =========================
# LISTAS PRINCIPAIS
# =========================

codigos = []
nomes = []
precos = []
estoques = []
categorias = []
vendidos = []

historico_vendas = []

caixa = 0.0


# =========================
# FUNÇÕES
# =========================

def cadastrar_produto():
    print("\n=== CADASTRAR PRODUTO ===")

    codigo = int(input("Código: "))

    if codigo <= 0:
        print("Código inválido!")
        return

    if codigo in codigos:
        print("Código já existe!")
        return

    nome = input("Nome: ")

    if nome == "":
        print("Nome inválido!")
        return

    preco = float(input("Preço: ").replace(",", "."))

    if preco <= 0:
        print("Preço inválido!")
        return

    estoque = int(input("Estoque: "))

    if estoque < 0:
        print("Estoque inválido!")
        return

    categoria = input("Categoria: ")

    if categoria == "":
        print("Categoria inválida!")
        return

    codigos.append(codigo)
    nomes.append(nome)
    precos.append(preco)
    estoques.append(estoque)
    categorias.append(categoria)
    vendidos.append(0)

    print("Produto cadastrado com sucesso!")


def listar_produtos():
    print("\n=== LISTAR PRODUTOS ===")
    print("1 - Todos")
    print("2 - Por categoria")
    print("3 - Apenas com estoque")
    print("4 - Faixa de preço")
    print("5 - Ordenado por preço")

    op = input("Escolha: ")

    if op == "1":
        for i in range(len(codigos)):
            mostrar_produto(i)

    elif op == "2":
        cat = input("Categoria: ")

        for i in range(len(codigos)):
            if categorias[i] == cat:
                mostrar_produto(i)

    elif op == "3":
        for i in range(len(codigos)):
            if estoques[i] > 0:
                mostrar_produto(i)

    elif op == "4":
        minimo = float(input("Preço mínimo: "))
        maximo = float(input("Preço máximo: "))

        for i in range(len(codigos)):
            if precos[i] >= minimo and precos[i] <= maximo:
                mostrar_produto(i)

    elif op == "5":

        indices = []

        for i in range(len(precos)):
            indices.append(i)

        print("1 - Crescente")
        print("2 - Decrescente")

        tipo = input("Escolha: ")

        # ORDENAÇÃO MANUAL
        for i in range(len(indices)):
            for j in range(i + 1, len(indices)):

                troca = False

                if tipo == "1":
                    if precos[indices[i]] > precos[indices[j]]:
                        troca = True

                elif tipo == "2":
                    if precos[indices[i]] < precos[indices[j]]:
                        troca = True

                if troca:
                    temp = indices[i]
                    indices[i] = indices[j]
                    indices[j] = temp

        for i in indices:
            mostrar_produto(i)


def mostrar_produto(i):
    print("----------------------")
    print("Código:", codigos[i])
    print("Nome:", nomes[i])
    print("Preço:", precos[i])
    print("Estoque:", estoques[i])
    print("Categoria:", categorias[i])


def buscar_produto():
    print("\n=== BUSCAR PRODUTO ===")
    busca = input("Digite código ou nome: ")

    achou = False

    for i in range(len(codigos)):

        if str(codigos[i]) == busca or nomes[i].lower() == busca.lower():
            mostrar_produto(i)
            achou = True

    if not achou:
        print("Produto não encontrado!")


def adicionar_ao_carrinho(carrinho_codigos, carrinho_qtd):
    print("\n=== ADICIONAR AO CARRINHO ===")

    codigo = int(input("Código do produto: "))

    if codigo not in codigos:
        print("Produto não existe!")
        return

    indice_produto = codigos.index(codigo)

    qtd = int(input("Quantidade: "))

    if qtd <= 0:
        print("Quantidade inválida!")
        return

    if qtd > estoques[indice_produto]:
        print("Estoque insuficiente!")
        return

    if codigo in carrinho_codigos:
        indice_carrinho = carrinho_codigos.index(codigo)
        carrinho_qtd[indice_carrinho] += qtd
    else:
        carrinho_codigos.append(codigo)
        carrinho_qtd.append(qtd)

    print("Produto adicionado!")


def remover_do_carrinho(carrinho_codigos, carrinho_qtd):
    print("\n=== REMOVER DO CARRINHO ===")

    codigo = int(input("Código: "))

    if codigo not in carrinho_codigos:
        print("Produto não está no carrinho!")
        return

    indice = carrinho_codigos.index(codigo)

    carrinho_codigos.pop(indice)
    carrinho_qtd.pop(indice)

    print("Item removido!")


def mostrar_carrinho(carrinho_codigos, carrinho_qtd):

    total = 0

    print("\n=== CARRINHO ===")

    for i in range(len(carrinho_codigos)):

        codigo = carrinho_codigos[i]
        qtd = carrinho_qtd[i]

        indice_produto = codigos.index(codigo)

        subtotal = precos[indice_produto] * qtd

        total += subtotal

        print("----------------")
        print("Produto:", nomes[indice_produto])
        print("Qtd:", qtd)
        print("Subtotal:", subtotal)

    print("TOTAL:", total)


def checkout(carrinho_codigos, carrinho_qtd):
    global caixa

    if len(carrinho_codigos) == 0:
        print("Carrinho vazio!")
        return

    subtotal = 0
    total_itens = 0

    resumo = ""

    for i in range(len(carrinho_codigos)):

        codigo = carrinho_codigos[i]
        qtd = carrinho_qtd[i]

        indice_produto = codigos.index(codigo)

        subtotal += precos[indice_produto] * qtd
        total_itens += qtd

        resumo += nomes[indice_produto] + " x" + str(qtd) + " | "

    desconto = 0
    taxa = 5.0

    cupom = input("Cupom: ")

    if cupom == "DESC10":
        if subtotal >= 50:
            desconto = subtotal * 0.10
            print("Cupom aplicado!")
        else:
            print("Subtotal insuficiente!")

    elif cupom == "FRETEGRATIS":
        taxa = 0
        print("Frete grátis aplicado!")

    elif cupom != "":
        print("Cupom inválido!")

    imposto = subtotal * 0.04

    total = subtotal - desconto + taxa + imposto

    print("Subtotal:", subtotal)
    print("Desconto:", desconto)
    print("Taxa:", taxa)
    print("Imposto:", imposto)
    print("TOTAL FINAL:", total)

    print("1 - Dinheiro")
    print("2 - Cartão")

    pagamento = input("Forma de pagamento: ")

    forma = ""

    if pagamento == "1":
        forma = "Dinheiro"

        valor_pago = float(input("Valor pago: "))

        if valor_pago < total:
            print("Valor insuficiente!")
            return

        troco = valor_pago - total

        print("Troco:", troco)

    elif pagamento == "2":
        forma = "Cartão"

    else:
        print("Pagamento inválido!")
        return

    # Atualizar estoque e vendas
    for i in range(len(carrinho_codigos)):

        codigo = carrinho_codigos[i]
        qtd = carrinho_qtd[i]

        indice_produto = codigos.index(codigo)

        estoques[indice_produto] -= qtd
        vendidos[indice_produto] += qtd

    caixa += total

    venda = (
        "Total: " + str(total) +
        " | Itens: " + str(total_itens) +
        " | Pagamento: " + forma +
        " | Produtos: " + resumo
    )

    historico_vendas.append(venda)

    carrinho_codigos.clear()
    carrinho_qtd.clear()

    print("Compra finalizada!")


def repor_estoque():
    print("\n=== REPOR ESTOQUE ===")

    codigo = int(input("Código: "))

    if codigo not in codigos:
        print("Produto não encontrado!")
        return

    qtd = int(input("Quantidade para repor: "))

    if qtd <= 0:
        print("Quantidade inválida!")
        return

    indice = codigos.index(codigo)

    estoques[indice] += qtd

    print("Estoque atualizado!")


def relatorios():
    print("\n=== RELATÓRIOS ===")

    if len(codigos) == 0:
        print("Nenhum produto cadastrado!")
        return
    
    print("Faturamento total:", caixa)

    # Mais vendido
    maior = vendidos[0]
    indice_maior = 0

    for i in range(len(vendidos)):
        if vendidos[i] > maior:
            maior = vendidos[i]
            indice_maior = i

    print("Mais vendido:", nomes[indice_maior], "-", maior)

    # Menor estoque
    menor = estoques[0]
    indice_menor = 0

    for i in range(len(estoques)):
        if estoques[i] < menor:
            menor = estoques[i]
            indice_menor = i

    print("Menor estoque:", nomes[indice_menor], "-", menor)

    # Categoria mais vendida
    categorias_unicas = []
    totais = []

    for i in range(len(categorias)):

        cat = categorias[i]

        if cat not in categorias_unicas:
            categorias_unicas.append(cat)
            totais.append(vendidos[i])

        else:
            indice = categorias_unicas.index(cat)
            totais[indice] += vendidos[i]

    maior_total = totais[0]
    indice_cat = 0

    for i in range(len(totais)):
        if totais[i] > maior_total:
            maior_total = totais[i]
            indice_cat = i

    print("Categoria mais vendida:",
          categorias_unicas[indice_cat])

    # Ticket médio
    if len(historico_vendas) > 0:
        ticket = caixa / len(historico_vendas)
        print("Ticket médio:", ticket)
    else:
        print("Sem vendas ainda.")


def mostrar_historico():
    print("\n=== HISTÓRICO ===")

    n = int(input("Mostrar últimas quantas vendas? "))

    inicio = len(historico_vendas) - n

    if inicio < 0:
        inicio = 0

    for i in range(inicio, len(historico_vendas)):
        print("-------------------")
        print(historico_vendas[i])


# =========================
# MENU PRINCIPAL
# =========================

def menu_principal():

    carrinho_codigos = []
    carrinho_qtd = []

    while True:

        print("\n===== SISTEMA LOJA =====")
        print("1 - Cadastrar produto")
        print("2 - Listar produtos")
        print("3 - Buscar produto")
        print("4 - Adicionar ao carrinho")
        print("5 - Remover do carrinho")
        print("6 - Mostrar carrinho")
        print("7 - Finalizar compra")
        print("8 - Repor estoque")
        print("9 - Relatórios")
        print("10 - Histórico")
        print("0 - Sair")

        op = input("Escolha: ")

        if op == "1":
            cadastrar_produto()

        elif op == "2":
            listar_produtos()

        elif op == "3":
            buscar_produto()

        elif op == "4":
            adicionar_ao_carrinho(
                carrinho_codigos,
                carrinho_qtd
            )

        elif op == "5":
            remover_do_carrinho(
                carrinho_codigos,
                carrinho_qtd
            )

        elif op == "6":
            mostrar_carrinho(
                carrinho_codigos,
                carrinho_qtd
            )

        elif op == "7":
            checkout(
                carrinho_codigos,
                carrinho_qtd
            )

        elif op == "8":
            repor_estoque()

        elif op == "9":
            relatorios()

        elif op == "10":
            mostrar_historico()

        elif op == "0":
            print("Saindo...")
            break

        else:
            print("Opção inválida!")


# =========================
# INICIAR SISTEMA
# =========================

menu_principal()