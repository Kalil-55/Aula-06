#Crie um dicionário vendas que armazena o número de vendas por vendedor. 
# As chaves são os nomes e os valores são as vendas 
# (ex: {"Ana": 10, "Bruno": 15, "Carla": 8}). 
# Adicione um novo vendedor, "Pedro", com 12 vendas. 
# Depois, remova a vendedora "Carla" do dicionário. 
# Por fim, calcule e imprima a soma total de todas as vendas restantes.

time_vendas = { 
    "Ana": 10,
    "Bruno": 15,
    "Carla": 8
    }
print(time_vendas)

time_vendas["Pedro"] = 12
print(time_vendas)

time_vendas.pop("Bruno") 
print(time_vendas)

total_vendas = 0
for valor in time_vendas.values():
    print(valor)
    print(total_vendas)
    total_vendas += valor
    print(total_vendas)

print(total_vendas)