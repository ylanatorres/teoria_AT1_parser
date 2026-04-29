class Transition:
    def __init__(self, state, edge, write_sym=None, direction='D'):
        # Proximo estado (qNext)
        self.state = state      
        
        # Simbolo que a maquina espera ler na fita (Edge)
        self.edge = edge        
        
        # Simbolo que a maquina vai escrever (se for None, repete o lido)
        self.write_sym = write_sym if write_sym is not None else edge.getC()
        
        # Direcao do movimento: 'D' para Direita, 'E' para Esquerda
        self.direction = direction 

    def getEdge(self): return self.edge
    def getState(self): return self.state
    def getWriteSym(self): return self.write_sym
    def getDirection(self): return self.direction

    def __repr__(self):
        # Representacao visual para ajudar a Pessoa 3 (Interface)
        read = self.edge.getC() if self.edge.getC() else '_'
        write = self.write_sym if self.write_sym else '_'
        return f'({read} -> {write}, {self.direction}) -> {self.state.getName()}'