def saudacao(nome):
 return f"Olá, {nome}! Bem-vindo ao software."
if __name__ == "__main__":
 nome = input("Digite seu nome: ")
 print(saudacao(nome))
 if not nome.strip():
 nome = "Usuário"
 return f"OLÁ, {nome.upper()}! BEM-VINDO AO SOFTWARE."
 return f"OLÁ, {nome.upper()}! BEM-VINDO AO SOFTWARE."
