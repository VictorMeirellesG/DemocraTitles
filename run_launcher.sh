#!/bin/bash
# Localiza a pasta real do projeto
PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$PROJECT_DIR"

# Ativa a venv (se não existir, ele avisa)
if [ -d ".venv" ]; then
    source .venv/bin/activate
else
    echo "❌ Erro: Ambiente virtual não encontrado!"
    echo "Por favor, rode o instalador './DemocraTitles_Linux.sh' primeiro."
    read -p "Pressione Enter para fechar..."
    exit 1
fi

# Roda o script. Se houver um arquivo (clique do mouse), ele passa pro Python.
if [ -z "$1" ]; then
    ./.venv/bin/python3 main.py
else
    ./.venv/bin/python3 main.py "$1"
fi

echo ""
read -p "Processo finalizado. Pressione Enter para fechar..."