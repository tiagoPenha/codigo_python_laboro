#forma 2, condicional 1
"""
senha = 123

while senha != 1234:
    senha =  int(input("informe sua senha: "))
print("obrigado por usar o sistema")

"""


#forma 3, condicional 2
tentativas = 3
while True:
    senha = input("informe sua senha: ")


    if senha == "aluno2" and tentativas > 0:
        print("acesso liberado")
        break #encerrar o comando

    if tentativas > 0:
        tentativas -= 1 #diminuindo tentativas

    if tentativas <= 0:
        print("sem tentativas")
        break