import os
import shutil
from datetime import datetime, timedelta

# --- CONFIGURAÇÕES ---
# Note: Se "user" for seu nome de usuário real no Windows, está certo. 
# Se não, use os.path.expanduser("~") para pegar o usuário automático.
# Todos os Direitos para TheBryan404
ORIGEM = os.path.expanduser("~/Downloads") 
LOG_ARQUIVO = "arquivos_copiados.log"

# Mapeamento de extensões para pastas de destino
DESTINOS = {
    '.txt': r'C:\Users\user\Documents\.TEXT\TXT',
    '.md':  r'C:\Users\user\Documents\.TEXT\MD',
    '.rar': r'C:\Users\user\Documents\.RAR\RAR',
    '.zip': r'C:\Users\user\Documents\.RAR\ZIP',
    '.html': r'C:\Users\user\Documents\.HTML',
    '.mp3':  r'D:\Musgo\MP3\Automatico',
    
    # Pasta para arquivos com mais de 1 semana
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

def organizar_downloads():
    ja_copiados = carregar_log()
    agora = datetime.now()
    uma_semana = timedelta(days=7)

    # Cria as pastas de destino se não existirem
    for pasta in DESTINOS.values():
        os.makedirs(pasta, exist_ok=True)

    # Lista os arquivos na pasta de origem
    try:
        arquivos = os.listdir(ORIGEM)
    except FileNotFoundError:
        print(f"Erro: A pasta {ORIGEM} não foi encontrada.")
        return

    for arquivo in arquivos:
        caminho_completo = os.path.join(ORIGEM, arquivo)
        
        # Pula se for pasta, se for o próprio log ou se já foi copiado
        if os.path.isdir(caminho_completo) or arquivo == LOG_ARQUIVO or arquivo in ja_copiados:
            continue

        extensao = os.path.splitext(arquivo)[1].lower()
        
        # Lógica de tempo (Baseada na data de criação)
        data_criacao = datetime.fromtimestamp(os.path.getctime(caminho_completo))
        
        if (agora - data_criacao) > uma_semana:
            destino_final = DESTINOS['LIXEIRA_BS4']
        elif extensao in DESTINOS:
            destino_final = DESTINOS[extensao]
        else:
            continue 

        caminho_destino = os.path.join(destino_final, arquivo)
        
        # Só copia se não existir um arquivo IGUAL no destino
        if not os.path.exists(caminho_destino):
            try:
                shutil.copy2(caminho_completo, caminho_destino)
                salvar_no_log(arquivo)
                print(f"Sucesso: {arquivo} enviado para {destino_final}")
            except Exception as e:
                print(f"Erro ao copiar {arquivo}: {e}")
        else:
            # Se já existe no destino mas não estava no log, adicionamos ao log para ignorar na próxima
            if arquivo not in ja_copiados:
                salvar_no_log(arquivo)

if __name__ == "__main__":
    organizar_downloads()