from abc import ABC, abstractmethod

class ILivroRepository(ABC):
    @abstractmethod
    def obter_todos(self): pass
    @abstractmethod
    def salvar_todos(self, livros): pass

class INotaFiscalRepository(ABC):
    @abstractmethod
    def salvar_nota(self, nota_fiscal): pass