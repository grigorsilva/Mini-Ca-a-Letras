nome = input ("Digite o seu nome: ")
encontrar = input ("Digite uma letra para encontrar no seu nome:")
if encontrar in nome:
    print (f' A letra {encontrar} foi encontrada no seu nome {nome}') 
else:
    print (f' A letra {encontrar} não foi encontrada no seu nome {nome}')