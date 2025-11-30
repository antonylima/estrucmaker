from pathlib import Path
import re


def parse_tree_universal(arquivo_tree):
    """Parser universal que entende indentação de tree"""
    with open(arquivo_tree, 'r', encoding='utf-8') as f:
        linhas = f.readlines()

    stack_pastas = []  # pilha para rastrear pasta atual
    arquivos_criar = []

    for linha in linhas:
        # Remove \n mas mantém espaços para calcular nível
        linha = linha.rstrip('\n')

        if not linha.strip() or linha.strip() == '/':
            continue

        # Calcula nível de indentação (cada nível = 4 chars: "│   ")
        nivel = 0
        temp = linha
        while temp.startswith('│   '):
            nivel += 1
            temp = temp[4:]  # remove "│   "

        # Remove símbolos tree (├──, └──, espaços)
        nome = re.sub(r'^[│├└─ ]+', '', temp).strip()

        if not nome:
            continue

        # Ajusta stack de pastas pro nível atual
        stack_pastas = stack_pastas[:nivel]

        if nome.endswith('/'):
            # É pasta - adiciona ao stack
            pasta = nome[:-1]  # remove /
            stack_pastas.append(pasta)
        else:
            # É arquivo - monta caminho completo
            if stack_pastas:
                caminho_completo = '/'.join(stack_pastas) + '/' + nome
            else:
                caminho_completo = nome
            arquivos_criar.append(caminho_completo)

    return arquivos_criar


def criar_estrutura_universal(arquivo_tree, pasta_base="meu_projeto"):
    """Cria estrutura a partir do arquivo tree"""
    arquivos = parse_tree_universal(arquivo_tree)
    base = Path(pasta_base)
    base.mkdir(exist_ok=True)

    print(f"📦 Criando {len(arquivos)} arquivos...\n")

    for caminho in arquivos:
        arquivo_path = base / caminho
        arquivo_path.parent.mkdir(parents=True, exist_ok=True)
        arquivo_path.write_text("")
        print(f"✅ {caminho}")

    print(f"\n🎉 Estrutura completa criada em: {base.absolute()}")


if __name__ == "__main__":
    criar_estrutura_universal("estruc", "new_project0")
