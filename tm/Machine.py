from State import State

class Machine:
    def __init__(self, q: State, w: str, _range: int):
        self.q = q              # Estado Inicial
        self.w = w              # Palavra de entrada
        self.fita = []          # A fita da maquina
        self.range = _range     # Extensao da fita para os lados
        self.current = _range   # Posicao da cabeca (comeca no meio)
        
        self.set_fita_space(_range)
        self.init_fita(w)

    def set_fita_space(self, _range):
        # Inicializa a fita com None (que trataremos como simbolo vazio '_')
        # Criamos um espaco grande o suficiente para a maquina se mover
        self.fita = [None] * (_range * 2 + len(self.w) + 10)

    def init_fita(self, w):
        # Coloca a palavra de entrada na fita a partir da posicao atual
        temp_pos = self.current
        for a in list(w):
            self.fita[temp_pos] = a
            temp_pos += 1
        # Apos carregar, a cabeca de leitura volta para o inicio da palavra
        # (Ou voce pode manter onde desejar, conforme a logica do teste)

    def run(self):
        print(f"--- Iniciando Execução da MT ---")
        print(f"Entrada: {self.w}")
        
        while True:
            # 1. Le o simbolo sob a cabeca
            char_under_head = self.fita[self.current]
            
            # 2. Busca a transicao correspondente no estado atual
            t = self.q.transition(char_under_head)
            
            if t is None:
                # Se nao ha transicao, a maquina para.
                break
                
            # 3. Extrai os dados da transicao (Refatorada na Pessoa 1)
            qNext = t.getState()
            write_val = t.getWriteSym()
            direction = t.getDirection()
            
            # 4. ACAO: Escreve na fita
            old_char = char_under_head if char_under_head else '_'
            self.fita[self.current] = write_val
            
            # 5. ACAO: Move a cabeca (D = Direita, E = Esquerda)
            if direction == 'D' or direction == '>':
                self.current += 1
            elif direction == 'E' or direction == '<':
                self.current -= 1
            
            # 6. Atualiza o estado atual
            print(f"Estado: {self.q.getName()} | Leu: {old_char} -> Escreveu: {write_val if write_val else '_'} | Moveu: {direction} | Novo Estado: {qNext.getName()}")
            self.q = qNext
            
            # 7. Criterio de Parada: Estado Final (Aceitacao)
            if self.q.isFinal:
                break

        return self.print_result()

    def print_result(self):
        # Limpa a fita de 'Nones' para mostrar apenas o resultado final legivel
        result_fita = "".join([str(x) if x is not None else "_" for x in self.fita]).strip("_")
        print(f"\n--- Fim da Execução ---")
        print(f"Conteúdo Final da Fita: {result_fita}")
        
        if self.q.isFinal:
            print(f"STATUS: ACEITO pelo estado {self.q.getName()}")
        else:
            print(f"STATUS: REJEITADO / TRAVOU no estado {self.q.getName()}")
            
        return self.q.isFinal