def calcular_media(*notas):
    # 1. Verifica se foram informadas pelo menos duas notas
    if len(notas) < 2:
        raise ValueError("Erro: É necessário informar pelo menos duas notas.")

    # 2. Trata notas fora do intervalo permitido (0 a 10)
    for nota in notas:
        if not isinstance(nota, (int, float)):
            raise TypeError(f"Erro: '{nota}' não é um valor numérico válido.")
        if nota < 0 or nota > 10:
            raise ValueError(f"Erro: A nota {nota} está fora do intervalo permitido (0 a 10).")

    
    media = sum(notas) / len(notas)
    
    if media < 6:
        situacao = "Reprovado (abaixo de 6)"
    elif media == 6:
        situacao = "Aprovado no limite (igual a 6)"
    else:
        situacao = "Aprovado (acima de 6)"

    return round(media, 2), situacao



print("--- 1. Testes de Média (Abaixo, Igual e Acima de 6) ---")
print("Notas (4.0, 5.0):", calcular_media(4.0, 5.0))          
print("Notas (6.0, 6.0, 6.0):", calcular_media(6.0, 6.0, 6.0)) 
print("Notas (7.5, 8.5, 9.0):", calcular_media(7.5, 8.5, 9.0)) 

print("\n--- 2. Testes nos Limites (0 e 10) ---")
print("Notas (0, 0):", calcular_media(0, 0))                   
print("Notas (10, 10):", calcular_media(10, 10))               
print("Notas (0, 10):", calcular_media(0, 10))                 

print("\n--- 3. Testes de Tratamento de Erro (Fora do intervalo / Quantidade) ---")
casos_invalidos = [
    (-1, 8),      
    (7, 10.5),     
    (8,)           
]

for caso in casos_invalidos:
    try:
        print(f"Testando {caso}:", calcular_media(*caso))
    except ValueError as erro:
        print(f"Testando {caso} -> Capturado com sucesso: {erro}")