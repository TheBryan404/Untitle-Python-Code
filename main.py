import os
import shutil
from datetime import datetime, timedelta

# --- CONFIGURAÇÕES ---
ORIGEM = os.path.expanduser("~/Downloads")
LOG_ARQUIVO = os.path.join(os.path.dirname(__file__), "arquivos_copiados.log")

DESTINOS = {
    '.txt': r'C:\Users\user\Documents\.TEXT\TXT',
    '.md':  r'C:\Users\user\Documents\.TEXT\MD',
    '.rar': r'C:\Users\user\Documents\.RAR\RAR',
    '.zip': r'C:\Users\user\Documents\.RAR\ZIP',
    '.html': r'C:\Users\user\Documents\.HTML',
    '.mp3':  r'D:\Musgo\MP3\Automatico',
    'LIXEIRA_BS4': r'C:\Users\user\Documents\BeautifulSoup'
}

def carregar_log():
    if not os.path.exists(LOG_ARQUIVO):
        return set()
    with open(LOG_ARQUIVO, 'r', encoding='utf-8') as f:
        return set(line.strip() for line in f)

def salvar_no_log(nome_arquivo):
    with open(LOG_ARQUIVO, 'a', encoding='utf-8') as f:
        f.write(nome_arquivo + '\n')

def organizar():
    ja_copiados = carregar_log()
    agora = datetime.now()
    uma_semana = timedelta(days=7)

    for pasta in DESTINOS.values():
        os.makedirs(pasta, exist_ok=True)

    for arquivo in os.listdir(ORIGEM):
        caminho_origem = os.path.join(ORIGEM, arquivo)
        if os.path.isdir(caminho_origem) or arquivo in ja_copiados:
            continue

        extensao = os.path.splitext(arquivo)[1].lower()
        data_criacao = datetime.fromtimestamp(os.path.getctime(caminho_origem))

        if (agora - data_criacao) > uma_semana:
            pasta_destino = DESTINOS['LIXEIRA_BS4']
        elif extensao in DESTINOS:
            pasta_destino = DESTINOS[extensao]
        else:
            continue

        caminho_destino = os.path.join(pasta_destino, arquivo)

        if not os.path.exists(caminho_destino):
            try:
                shutil.copy2(caminho_origem, caminho_destino)
                salvar_no_log(arquivo)
                print(f"Copiado: {arquivo}")
            except Exception as e:
                print(f"Erro em {arquivo}: {e}")

if __name__ == "__main__":
    organizar()
