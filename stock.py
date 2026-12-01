


# cada peça: [nome, preço unitário, quantidade, stock minimo]
pecas =[
    ["farolim", 50, 10, 20],
    ["farol dir", 150, 5, 4],
    ["Kit embraiagem", 400, 6, 3],
    ["Disco travao", 85, 2, 4],
    ["pastilha travao", 60, 20, 5],
    ["Sensor", 15, 10, 4]
    
    ]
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










