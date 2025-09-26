import mysql.connector

conexao=mysql.connector.connect(
    host="localhost",
    username="root",
    password="root",
    database="sistema"
)

cursor=conexao.cursor()

class Usuario:
    def _init_(self, nome, email, ids, senha):
        self.nome = nome
        self.email = email
        self.ids = ids
        self.senha = senha

    def cadastro(self, cursor, conexao):
        cursor.execute("SELECT * FROM usuarios WHERE email = %s", (self.email))
        if cursor.fetchone():
            print("Já existe um usuário com este email.")
            return
        
        cursor.execute 
        ("INSERT INTO usuarios(nome, email, senha) VALUES (%s, %s, %s)", 
        (self.nome, self.email, self.senha)
        )

        conexao.commit()
        print(f"{self.nome} cadastrado com sucesso")

if opcao == "1":
    nome = input("Nome: ")
    email = input("E-mail: ")
    senha = input( "Senha:(8 numeros) ")
    usuario = Usuario(nome,email,senha)
    usuario.cadastrar(cursor, conexao)

elif opcao == "2":
    email = input("E-mail")
    senha = input("Senha: ")
    usuario = Usuario("", email,senha)
    usuario.login(cursor)

elif opcao == "3":
    cursor.close()
    conexao.close()
    print("Encerrando sistema...")

else: 
    print("Opcao invalida!")