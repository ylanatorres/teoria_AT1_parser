from Edge import Edge
from Transition import Transition

class State:
    def __init__(self, name: str):
        self.name = name
        self.isFinal = False
        self.transitions = []

    def getName(self): return self.name
	
    def setFinal(self): self.isFinal = True

    def addTransition(self, state, c: str):
        return self.addTransitions(state, Edge.instance(c))

    def addTransition(self, state, c: str, write_c: str = None, direction: str = 'D'):
        # Agora passamos write_c (o que escrever) e direction (D ou E)
        return self.addTransitions(state, Edge.instance(c), write_c, direction)

    def addTransitions(self, state, edge, write_c, direction):
        # Cria a transição com a nova lógica da Pessoa 1
        transition = Transition(state, edge, write_c, direction)
        
        # Evita duplicatas simples
        if transition not in self.transitions:
            self.transitions.append(transition)
        return self

    def transition(self, _c: str):
        for t in self.transitions:
            e = t.getEdge()
            if e.getC()!=None and e.getC()==_c:
                return t
        return None
    
    def equals(self, s):
        if isinstance(s, State):
            return s.getName()==self.getName()
        return False
    
    def hashCode(self):
        return hash(self.getName())

