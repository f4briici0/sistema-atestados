🩺 Sistema de Atestados — README

✨ Visão Geral

O Sistema de Atestados é uma aplicação local desenvolvida para gerenciar
atestados médicos e arquivos relacionados de forma simples e organizada.

A aplicação permite cadastrar usuários, registrar atestados, anexar
documentos e armazenar arquivos automaticamente no servidor local.

---

🧱 Tecnologias Utilizadas

- 🐍 Python
- 🌐 Flask (API REST)
- 🔄 Flask-CORS
- 📦 JSON como banco de dados local
- 📁 Upload de arquivos (Base64 → arquivo físico)
- 🖥️ Interface Web local

---

📁 Estrutura do Projeto

ATESTADOS/ │ ├── run.pyw → Inicializador do sistema │ └── WEB/ ├──
server.pyw → Backend Flask ├── index.html → Interface web ├──
database.json → Banco de dados └── uploads/ → Arquivos enviados

---

🚀 Como Executar

1️⃣ Execute:

run.pyw

O sistema irá:

- ✅ Iniciar o servidor Flask
- 🌐 Abrir automaticamente a interface web

---

🔌 API

📊 Dados

Método Endpoint Descrição

---

GET /api/data Retorna todos os dados
POST /api/data Sincroniza alterações

📁 Arquivos

Método Endpoint Descrição

---

GET /uploads/ Serve arquivos enviados
POST /api/delete-file Remove arquivo físico

---

💾 Funcionamento

- Os dados são armazenados em database.json.
- Arquivos enviados em Base64 são convertidos automaticamente em
  arquivos físicos.
- Cada atestado pode conter múltiplos anexos.
- Os arquivos ficam disponíveis via URL local.

---

🔒 Observações

- Sistema projetado para uso local.
- Não utiliza banco de dados externo.
- Uploads são salvos automaticamente na pasta uploads.

---

🎯 Melhorias Futuras

- 🔐 Autenticação de usuários
- ☁️ Banco de dados real (PostgreSQL/MySQL)
- 🧾 Exportação de relatórios
- 📊 Dashboard de vencimentos
- 🌍 Deploy em servidor online

---

👨‍💻 Autor

Projeto desenvolvido por Fabricio Ferreira de Lima
Estudante de programação com foco em Back-End.

---

⭐ Licença

Uso livre para fins educacionais e pessoais.

---

🩺 Sistema simples e eficiente para gestão de atestados e documentos
médicos.
