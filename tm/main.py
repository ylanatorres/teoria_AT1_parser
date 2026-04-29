import os
from State import State
from Machine import Machine

# --- PARTE DA PESSOA 1: O PARSER ---
def carregar_e_rodar_mt(caminho_arquivo):
    if not os.path.exists(caminho_arquivo):
        print(f"Erro: Arquivo {caminho_arquivo} não encontrado!")
        return

    estados = {}
    fita_inicial = ""
    estado_inicial_nome = ""
    estado_final_nome = ""

    with open(caminho_arquivo, 'r') as f:
        linhas = f.readlines()

    instrucoes_raw = []

    for linha in linhas:
        linha = linha.strip()
        if not linha or linha.startswith(('@', '#')):
            continue
        
        if linha.startswith('fita'):
            fita_inicial = linha.split()[1]
        elif linha.startswith('init'):
            estado_inicial_nome = linha.split()[1]
        elif linha.startswith('accept'):
            estado_final_nome = linha.split()[1]
        elif ',' in linha:
            instrucoes_raw.append(linha)

    def obter_estado(nome):
        if nome not in estados:
            estados[nome] = State(nome)
        return estados[nome]

    if estado_final_nome:
        obter_estado(estado_final_nome).setFinal()

    for inst in instrucoes_raw:
        partes = [p.strip() for p in inst.split(',')]
        if len(partes) == 5:
            st_atual = obter_estado(partes[0])
            lido = partes[1] if partes[1] != '_' else None
            st_prox = obter_estado(partes[2])
            escrito = partes[3] if partes[3] != '_' else None
            direcao = partes[4]
            st_atual.addTransition(st_prox, lido, escrito, direcao)

    q_init = estados.get(estado_inicial_nome)
    if q_init:
        # Criamos a maquina com o range de 20 para as laterais
        mt = Machine(q_init, fita_inicial, 20)
        mt.run()
    else:
        print("Erro: Estado inicial não definido no arquivo.")

# --- EXECUÇÃO ---
if __name__ == "__main__":
    # Agora a funcao existe e sera chamada corretamente
    carregar_e_rodar_mt("fonte.mt")