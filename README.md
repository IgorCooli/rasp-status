# Rasp-Status

Aplicação web Flask para monitorar o status do Raspberry Pi, exibindo informações sobre CPU, memória, disco, temperatura e containers Docker.

## 🚀 Funcionalidades

- **Monitoramento de CPU**: Exibe o percentual de uso da CPU
- **Monitoramento de Memória**: Mostra uso e total de memória RAM
- **Monitoramento de Disco**: Exibe uso e espaço total do disco
- **Temperatura**: Monitora a temperatura da CPU (quando disponível)
- **Containers Docker**: Lista todos os containers Docker com seus status, portas e informações

## 📋 Pré-requisitos

- Python 3.11+
- pip
- Docker (opcional, para monitoramento de containers)

## 🔧 Instalação

1. Clone o repositório:
```bash
git clone https://github.com/seu-usuario/rasp-status.git
cd rasp-status
```

2. Crie um ambiente virtual:
```bash
python3 -m venv venv
source venv/bin/activate  # No Linux/Mac
# ou
venv\Scripts\activate  # No Windows
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

## 🐳 Executando com Docker

1. Construa a imagem:
```bash
docker build -t rasp-status .
```

2. Execute o container:
```bash
docker run -d -p 5000:5000 --name rasp-status --privileged rasp-status
```

O `--privileged` é necessário para acessar informações do sistema como temperatura da CPU.

## 💻 Executando Localmente

Execute a aplicação:
```bash
python app.py
```

A aplicação estará disponível em `http://localhost:5000/status`

## 📦 Dependências

- **Flask**: Framework web
- **psutil**: Biblioteca para informações do sistema
- **docker**: SDK do Docker (opcional)

## 📝 Estrutura do Projeto

```
rasp-status/
├── app.py              # Aplicação principal
├── requirements.txt    # Dependências Python
├── Dockerfile         # Configuração Docker
├── templates/
│   └── status.html    # Template HTML
└── README.md          # Este arquivo
```

## 🌐 Endpoints

- `GET /status`: Página principal com informações do sistema

## 📄 Licença

Este projeto está sob a licença MIT.

