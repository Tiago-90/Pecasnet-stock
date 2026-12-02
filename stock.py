
import csv

pecas=[]


with open("stock.csv", encoding="utf-8-sig") as ficheiro:
    leitor = csv.reader(ficheiro, delimiter=";")
    next(leitor)


    for linha in leitor:

        if linha[2]=="":
            continue

        nome=linha[1]
        quantidade=int(linha[2])
        preco_unitario=float(linha[3].replace("€","").replace(",",".").strip())
        stock_minimo=int(linha[5])
        pecas.append([nome,preco_unitario,quantidade,stock_minimo])

total = 0

 # Criei um ciclo(for) para que seja feita a análise das peças e respetivos calculos num só bloco, neste ciclo também faz análise do estado se é necessário "ENCOMENDAR" ou se o stock está "OK"  
for nome, preço_unitario, quantidade, stock_minimo in pecas:

    valor_stock_cada_peca = quantidade*preço_unitario

    total += valor_stock_cada_peca 



    if quantidade <= stock_minimo:
        estado = "ENCOMENDAR"
    else:
        estado =  "OK"

    # Este print é onde digo ao programa para mostrar o Nome, preço Unitário, Quantidade, Stock Minimo, Valor do stock de cada peça e o seu Estado

    print(f"{nome}, {preço_unitario} euros, {quantidade} und, {stock_minimo} und, {valor_stock_cada_peca} euros, {estado}")

   
    
# Neste print basicamente o programa diz qual o valor total do stock
print(f"O valor do stock é de {total} euros.")













