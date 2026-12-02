# Canal Seguro

Sistema web desenvolvido como parte do Projeto Integrador VI-B, com o objetivo de permitir o registro e o gerenciamento de denúncias relacionadas à segurança da informação e à proteção de dados pessoais, considerando os princípios da Lei Geral de Proteção de Dados (LGPD).

## Sobre o projeto

O Canal Seguro é uma aplicação desenvolvida para oferecer um ambiente destinado ao registro de situações como vazamentos de dados, armazenamento inadequado de informações, compartilhamento não autorizado e atividades suspeitas.

O sistema permite que o denunciante escolha entre realizar uma denúncia anônima ou identificada, contribuindo para a confidencialidade das informações fornecidas.

As denúncias registradas podem ser consultadas e gerenciadas por usuários autorizados por meio do painel administrativo do Django.

## Funcionalidades

- Registro de denúncias anônimas e identificadas.
- Seleção da categoria da denúncia.
- Descrição detalhada da ocorrência.
- Armazenamento das denúncias em banco de dados.
- Separação dos dados pessoais do registro principal da denúncia.
- Consulta e gerenciamento das denúncias pelo painel administrativo.
- Atualização do status das denúncias.

## Tecnologias utilizadas

- Python
- Django
- HTML5
- CSS3
- JavaScript
- SQLite
- Git e GitHub

## Estrutura do projeto

    Projeto-integrador-VIB/
    │
    ├── config/
    │   ├── __init__.py
    │   ├── asgi.py
    │   ├── settings.py
    │   ├── urls.py
    │   └── wsgi.py
    │
    ├── denuncias/
    │   ├── migrations/
    │   ├── static/
    │   │   └── denuncias/
    │   │       └── style.css
    │   ├── templates/
    │   │   └── denuncias/
    │   │       ├── inicio.html
    │   │       ├── registrar.html
    │   │       └── confirmacao.html
    │   ├── __init__.py
    │   ├── admin.py
    │   ├── apps.py
    │   ├── models.py
    │   ├── tests.py
    │   ├── urls.py
    │   └── views.py
    │
    ├── .gitignore
    ├── manage.py
    └── README.md

## Como executar o projeto

### 1. Pré-requisitos

Antes de executar o projeto, é necessário ter instalado:

- Python 3.13 ou compatível.
- Git.

### 2. Clonar o repositório

Abra o terminal e execute:

    git clone https://github.com/gabriell-ant/Projeto-integrador-VIB.git

Entre na pasta do projeto:

    cd Projeto-integrador-VIB

### 3. Criar o ambiente virtual

Execute:

    py -m venv venv

Ative o ambiente virtual no Windows PowerShell:

    .\venv\Scripts\Activate.ps1

### 4. Instalar o Django

Com o ambiente virtual ativado, execute:

    python -m pip install django

### 5. Configurar o banco de dados

Execute as migrações para criar as tabelas necessárias:

    python manage.py migrate

### 6. Criar um usuário administrador

Para acessar o painel administrativo, crie um superusuário:

    python manage.py createsuperuser

Informe os dados solicitados pelo terminal.

### 7. Executar o servidor

Inicie o servidor de desenvolvimento:

    python manage.py runserver

A aplicação estará disponível no endereço:

http://127.0.0.1:8000/

O painel administrativo poderá ser acessado em:

http://127.0.0.1:8000/admin/

## Banco de dados

O projeto utiliza SQLite como sistema de gerenciamento de banco de dados.

As denúncias são armazenadas na tabela correspondente ao modelo Denuncia, enquanto os dados de identificação dos denunciantes são armazenados separadamente no modelo IdentificacaoDenunciante.

Essa separação permite que denúncias anônimas sejam registradas sem a necessidade de armazenar informações pessoais do denunciante.

## Gerenciamento das denúncias

O gerenciamento é realizado pelo painel administrativo do Django, que permite:

- Consultar as denúncias registradas.
- Filtrar registros por categoria, status e anonimato.
- Pesquisar denúncias.
- Alterar o status de uma ocorrência.
- Consultar os dados de identificação dos denunciantes, conforme as permissões de acesso.

## Objetivo acadêmico

O projeto busca aplicar conhecimentos de programação backend, persistência de dados, desenvolvimento web e conceitos relacionados à proteção de dados pessoais, à confidencialidade e à LGPD.

Desenvolvido como atividade do Projeto Integrador VI-B.