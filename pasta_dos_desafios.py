# "Ele esta nocauteado tudo que o mantém de pé é a poder de sua vontade" -Kakashi -(naruto)
import os

while True:

    nome_pasta = input("digite o nome da pasta que deseja criar: ").lower()
   
    print(nome_pasta)

    if not nome_pasta:
        print("Porfavor digite alguma coisa na próxima")
    else:
        try:
            os.makedirs(nome_pasta, exist_ok=False)
            print("sua pasta foi criada")
        except FileExistsError:
            print("essa pasta á existe")
        except OSError:
            print("algo esta errado")
        
    
    escolha = input("desaja continuar digite sim caso deseje, e não caso não deseje: ")
    print(escolha)

    if escolha == "não":
        break