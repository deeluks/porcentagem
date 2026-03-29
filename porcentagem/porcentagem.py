'''
from faker import Faker
fake = Faker('pt_br')
import random
import tkinter as tk


contador = 0
homem = 0
mulher = 0
total = 100

while contador < total:

    nome = fake.name()
    genero = fake.random_element(elements=('H', 'M'))
    idade = random.randint(0, 100)
    print(f"Nome: {nome}, Gênero: {genero}, Idade: {idade}")
    if genero == 'H':
        if 25 <= idade <= 90:
            homem += 1

    if genero == 'M':
        if 50 <= idade <= 75:
            mulher += 1

    contador += 1

porcentagem_mulher = (mulher / total) * 100
porcentagem_homem = (homem / total) * 100

print('----------------------------------------------------------------')
print('Porcentagem de mulheres (25-50): ',porcentagem_mulher, '%')
print('Porcentagem de homens (0-25):', porcentagem_homem, '%')
'''
import tkinter as tk

contador = 0
homem = 0
mulher = 0
total = 5

def enviar():
    global contador, homem, mulher

    nome = entrada_nome.get().strip()
    genero = genero_var.get()
    idade_texto = entrada_idade.get().strip()

    # validações
    if nome == "":
        resultado.config(text="Digite o nome")
        return

    if genero not in ['F', 'M']:
        resultado.config(text="Selecione o gênero")
        return

    if not idade_texto.isdigit():
        resultado.config(text="Idade inválida")
        return

    idade = int(idade_texto)

    # lógica
    if genero == 'H' and 50 <= idade <= 75:
        homem += 1

    elif genero == 'M' and 25 <= idade <= 50:
        mulher += 1

    contador += 1

    # limpar campos
    entrada_nome.delete(0, tk.END)
    entrada_idade.delete(0, tk.END)
    genero_var.set("Selecione")

    # progresso ou resultado final
    if contador < total:
        resultado.config(text=f"Pessoa {contador+1} de {total}")
    else:
        porcentagem_mulher = (mulher / total) * 100
        porcentagem_homem = (homem / total) * 100

        resultado.config(
            text=f"Mulheres (25-50): {porcentagem_mulher:.2f}%\n"
                 f"Homens (0-25): {porcentagem_homem:.2f}%"
        )

        botao.config(state="disabled")

# janela
janela = tk.Tk()
janela.title("Cadastro de Pessoas")
janela.update_idletasks()

largura = 250
altura = 280

largura_tela = janela.winfo_screenwidth()
altura_tela = janela.winfo_screenheight()

x = (largura_tela // 2) - (largura // 2)
y = (altura_tela // 2) - (altura // 2)

janela.geometry(f"{largura}x{altura}+{x}+{y}")

# Nome
tk.Label(janela, text="Nome:").pack()
entrada_nome = tk.Entry(janela)
entrada_nome.pack()

# Gênero (dropdown)
tk.Label(janela, text="Gênero:").pack()
genero_var = tk.StringVar(value="Selecione")

opcoes_genero = ["F", "M"]
menu_genero = tk.OptionMenu(janela, genero_var, *opcoes_genero)
menu_genero.pack()

# Idade
tk.Label(janela, text="Idade:").pack()
entrada_idade = tk.Entry(janela)
entrada_idade.pack()

# Botão
botao = tk.Button(janela, text="Enviar", command=enviar)
botao.pack(pady=10)

# Resultado
resultado = tk.Label(janela, text="Pessoa 1 de 5")
resultado.pack()

janela.mainloop()