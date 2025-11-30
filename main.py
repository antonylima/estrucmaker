from pathlib import Path

""" root = Path("meu_projeto")
dirs = [
    "src",
    "src/app",
    "src/tests",
    "data/raw",
    "data/processed",
    "logs",
]

for d in dirs:
    (root / d).mkdir(parents=True, exist_ok=True)
"""
"""from pathlib import Path

arquivo = Path("meu_projeto/logs/app.log")
arquivo.parent.mkdir(parents=True, exist_ok=True)  # garante as pastas
arquivo.touch(exist_ok=True)  # cria o arquivo se não existir
"""
from pathlib import Path

# Define a estrutura completa com conteúdo inicial opcional
estrutura = {
    "config": {
        "database.php": "<?php\n// Configuração do banco de dados\nreturn [\n    'host' => 'localhost',\n    'dbname' => 'meu_projeto',\n];\n",
        "config.php": "<?php\n// Configurações gerais do app\nreturn [\n    'debug' => true,\n    'app_name' => 'Meu Projeto',\n];\n",
    },
    "css": {
        "style.css": "/* Estilos principais */\nbody { font-family: Arial, sans-serif; }\n",
    },
    "js": {
        "script.js": "// JavaScript principal\ndocument.addEventListener('DOMContentLoaded', function() {\n    console.log('App carregado');\n});\n",
    },
    "includes": {
        "header.php": "<?php include 'config/config.php'; ?>\n<!DOCTYPE html>\n<html>\n<head>\n    <title><?= $config['app_name'] ?></title>\n    <link rel='stylesheet' href='css/style.css'>\n</head>\n<body>\n",
        "footer.php": "</body>\n</html>\n",
        "functions.php": "<?php\n// Funções utilitárias\nfunction debug($var) {\n    echo '<pre>'; var_dump($var); echo '</pre>';\n}\n",
    },
    "pages": {
        "index.php": "<?php include 'includes/header.php'; ?>\n<h1>Página Inicial</h1>\n<script src='js/script.js'></script>\n<?php include 'includes/footer.php'; ?>\n",
        "add.php": "<?php include 'includes/header.php'; ?>\n<h1>Adicionar</h1>\n<?php include 'includes/footer.php'; ?>\n",
        "edit.php": "<?php include 'includes/header.php'; ?>\n<h1>Editar</h1>\n<?php include 'includes/footer.php'; ?>\n",
        "view.php": "<?php include 'includes/header.php'; ?>\n<h1>Visualizar</h1>\n<?php include 'includes/footer.php'; ?>\n",
    },
    "api": {
        "files.php": "<?php\n// API para arquivos\nheader('Content-Type: application/json');\necho json_encode(['status' => 'ok']);\n",
        "delete.php": "<?php\n// API para deletar\nheader('Content-Type: application/json');\necho json_encode(['deleted' => true]);\n",
    },
}

# Arquivos na raiz
raiz_arquivos = {
    "db.php": "<?php\n// Conexão com banco\n$config = include 'config/database.php';\n// código de conexão aqui\n",
    "index.php": "<?php\ninclude 'includes/header.php';\ninclude 'pages/index.php';\ninclude 'includes/footer.php';\n",
}

base = Path("zai")  # ou Path(".")

# Cria pastas e arquivos das subpastas
for pasta, arquivos in estrutura.items():
    pasta_path = base / pasta
    pasta_path.mkdir(parents=True, exist_ok=True)
    for nome_arquivo, conteudo in arquivos.items():
        arquivo_path = pasta_path / nome_arquivo
        arquivo_path.write_text(conteudo, encoding="utf-8")

# Cria arquivos na raiz
for nome_arquivo, conteudo in raiz_arquivos.items():
    arquivo_path = base / nome_arquivo
    arquivo_path.write_text(conteudo, encoding="utf-8")

print(f"Estrutura criada em: {base.absolute()}")
