## 📚 README do Projeto: Sistema Multiagentes de Suporte e Vendas

Este é um projeto de um sistema multiagentes projetado para fornecer suporte abrangente aos usuários sobre a plataforma e os cursos, auxiliar na seleção de novos cursos para compra e oferecer suporte contínuo aos alunos durante o aprendizado.

---

### 🚀 Visão Geral do Sistema

O sistema é dividido em duas principais rotas de interação para atender a diferentes públicos e necessidades:

1.  **Rota de Agentes Públicos (Pré-venda e FAQ):** Interage com o público em geral, focada em responder dúvidas sobre a plataforma e recomendar cursos.
2.  **Rota do Agente Professor (Pós-venda/Suporte ao Aluno):** Auxilia alunos matriculados durante o desenvolvimento do curso.

---

### ⚙️ Arquitetura e Componentes Principais

O projeto utiliza uma pilha de tecnologias moderna e performática:

| Componente | Uso Principal |
| :--- | :--- |
| **Django Rest Framework** | Construção da API RESTful para comunicação com os agentes. |
| **uv** | Gerenciamento de dependências e instalações rápidas. |
| **Docker** | Containerização do ambiente para garantir a consistência entre desenvolvimento e produção. |
| **Redis** | Armazenamento de sessões para gerenciar o estado das conversas. |
| **PostgreSQL** | Banco de dados principal para armazenamento de dados da plataforma e usuários. |
| **Qdrant** | Banco de dados vetorial para Retrieval-Augmented Generation (**RAG**). |

---

### 🗺️ Fluxo de Interação

#### 1. 🌐 Agentes Públicos (FAQ e Recomendação)

Esta rota lida com o tráfego de usuários não autenticados ou em fase de pré-venda. O **Router** é o ponto de entrada que decide qual agente especializado será acionado.

```mermaid
graph TD
    A[Usuário: Input de Dúvida/Ajuda] --> R(Router de Agentes);

    subgraph Agentes Públicos
        R -->|Dúvida sobre Plataforma/Cursos| F(Agente FAQ);
        R -->|Ajuda na Escolha de Curso| C(Agente Recomendação);
        F --> Q[RAG Qdrant: Base FAQ/Plataforma];
        Q --> F;
        C --> D[DuckDB: Análise de Dados/Regras];
        D --> C;
    end
```
2. 🎓 Agente Professor (Suporte ao Aluno)

Esta rota é acessada por alunos autenticados que buscam assistência dentro de um curso específico, utilizando o RAG com a base de conhecimento daquele curso.
Snippet de código
```mermaid
graph TD
    A[Aluno Logado: Dúvida no Curso] --> P(Agente Professor);
    P --> Q[Banco Vetorial: Qdrant Base de Conhecimento do Curso];
    Q --> P;
```
🛠️ Configuração e Desenvolvimento

Pré-requisitos

    Docker e Docker Compose

    Python 3.x

    uv (recomendado para gerenciar dependências)

🐳 Inicialização com Docker Compose

O arquivo docker-compose.yml está configurado para levantar todos os serviços necessários (API, Postgres, Redis, Qdrant).

Construção das imagens (Opcional, mas recomendado para garantir a mais recente):
```Bash

docker-compose build
```
Nota: A imagem da API usa a multi-stage build para otimizar o ambiente de produção.

Inicialização dos serviços:
```Bash

docker-compose up -d
```
Execução de migrações no Django:
```Bash

docker-compose exec api python manage.py migrate
```
📦 Instalação Local (Ambiente de Desenvolvimento)

Caso opte por rodar a API localmente e os demais serviços com Docker:

Levantar apenas os serviços de infraestrutura:
```Bash

docker-compose up -d postgres redis qdrant
```
Instalar dependências usando uv:
```Bash

# Se você ainda não tem o uv
# pip install uv

uv venv
source .venv/bin/activate
uv pip install -r requirements.txt
```
Executar o servidor Django:
```Bash

python manage.py runserver
```
🔑 Boas Práticas e Produção

 - Docker Multi-Stage Build: A imagem Docker da API utiliza multi-stage builds para separar o ambiente de desenvolvimento (com dependências de build) do ambiente de produção (imagem final mínima e segura), resultando em imagens mais leves e rápidas.

 - Variáveis de Ambiente: Todas as credenciais e configurações de secrets (banco de dados, Redis, chaves de API, etc.) devem ser gerenciadas via variáveis de ambiente (e.g., em um arquivo .env fora do controle de versão).

 - Testes Automatizados: Garanta a robustez do sistema com testes unitários e de integração, especialmente para as rotas dos agentes e a lógica do Router.

🤝 Contribuição

 - Faça um fork do projeto.

 - Crie uma branch para sua funcionalidade (git checkout -b feature/nova-funcionalidade).

 - Faça o commit das suas alterações (git commit -m 'feat: Adiciona nova funcionalidade X').
 
 - Faça o push para a branch (git push origin feature/nova-funcionalidade).

 - Abra um Pull Request.