


# cada peça: [nome, preço unitário, quantidade, stock minimo]
pecas =[
    ["farolim", 50, 10, 20],
    ["farol dir", 150, 5, 4],
    ["Kit embraiagm", 400, 6, 3],
    ["Disco travao", 85, 2, 4],
    ["pastilha travao", 60, 20, 5],
    ["Sensor", 15, 10, 4]
    
    ]
total = 0

for nome, preço_unitario, quantidade, stock_minimo in pecas:

    valor_stock_cada_peca = quantidade*preço_unitario

    total += valor_stock_cada_peca 



    if quantidade <= stock_minimo:
        estado = "ENCOMENDAR"
    else:
        estado =  "OK"

    print(f"{nome}, {preço_unitario} euros, {quantidade} und, {stock_minimo} und, {valor_stock_cada_peca} euros, {estado}")

   
    

print(f"O valor do stock é de {total} euros.")










