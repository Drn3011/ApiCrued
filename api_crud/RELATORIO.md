# AT4 – API com 4 Operações CRUD  
## Teste de Software – GPE01M30056  
### Desenvolvido por: *Davi Rodrigues Neiva*

---

## 📌 1. Objetivo da Atividade

Desenvolver uma API conectada a um banco de dados, realizando as quatro operações básicas de CRUD sobre usuários:

- **GET** – Buscar todos os usuários  
- **POST** – Criar um novo usuário  
- **PUT** – Atualizar um usuário existente  
- **DELETE** – Remover um usuário  

A API foi construída utilizando **FastAPI**, **SQLite** e **SQLAlchemy**.

---

## 2. Estrutura do Projeto

api_crud/
│── app/
│ ├── main.py
│ ├── database.py
│ ├── crud.py
│ ├── models.py
│ ├── schemas.py
│── tests/
│ └── test_endpoints.py
│── banco.db
│── requirements.txt
│── RELATORIO.md


---

## 3. Endpoints Implementados

| Ação                    | Método | Endpoint         | Descrição                        |
|-------------------------|--------|------------------|-----------------------------------|
| Buscar usuários         | GET    | `/usuarios`      | Retorna lista de usuários         |
| Criar novo usuário      | POST   | `/usuarios`      | Cria um novo usuário              |
| Atualizar usuário       | PUT    | `/usuarios/{id}` | Atualiza os dados de um usuário   |
| Deletar usuário         | DELETE | `/usuarios/{id}` | Remove um usuário                 |

---

## 4. Evidências dos Testes Realizados (Swagger)

### **GET /usuarios – Listar Usuários**
![GET](imagens/get.png)

---

### **POST /usuarios – Criar Novo Usuário**
![POST](imagens/post.png)
![POST](imagens/post2.png)
---

### **PUT /usuarios/{id} – Atualizar Usuário**
![PUT](imagens/put.png)
![PUT](imagens/put2.png)
---

### **DELETE /usuarios/{id} – Remover Usuário**
![DELETE](imagens/delete.png)
![DELETE](imagens/delete2.png)

---

 5. Testes Automatizados (pytest)

Os testes foram executados utilizando pytest, validando:

Inicialização da API

Criação de usuário via POST

Listagem de usuários via GET

Funcionamento completo do CRUD

📸 Evidência da execução do pytest:

Resultado obtido:

1 passed in 0.65s


Isso confirma que todos os testes passaram com sucesso, garantindo que a API está funcionando corretamente.

✅ 6. Conclusão

A API foi desenvolvida com sucesso utilizando FastAPI, SQLite e SQLAlchemy, atendendo a todos os requisitos da atividade AT4.

Foram implementados e testados:

Operações CRUD (GET, POST, PUT, DELETE)

Testes manuais via Swagger

Testes automatizados com pytest

Documentação detalhada com imagens e estrutura do projeto

O sistema está funcional, bem estruturado e pronto para entrega.