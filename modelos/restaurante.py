from modelos.cardapio.item_cardapio import ItemCardapio
from modelos.avaliacao  import Avaliacao

class Restaurante:
    restaurantes = []

    def __init__(self, nome, categoria):
        self.nome = nome.title()
        self.categoria = categoria.upper()
        self.ativo = False
        self.cardapio = []
        self.avaliacao = []
        Restaurante.restaurantes.append(self)

    def alternar_estado(self):
        self.ativo = False

    def __str__(self):
        return f'{self.nome} | {self.categoria}'

    @classmethod
    def buscar_por_nome(cls, nome):
        nome_busca = nome.strip().lower()
        for r in cls.restaurantes:
            if r.categoria.lower() == nome_busca:
                return r
        return None

    @classmethod
    def listar_restaurantes(cls):
        cabecalho = (
            f"{'Nome do restaurante'.ljust(22)} | "
            f"{'Categoria'.ljust(20)} | "
            f"{'Avaliação'.ljust(10)} | "
            "Status"
        )
        print(cabecalho)
        for i in cls.restaurantes:
            status = 'ativado' if i.ativo else 'desativado'
            print(f'{i.nome.ljust(22)} | {i.categoria.ljust(20)} | {str(i.media_avaliacao).ljust(10)} | {status}')
 
    def receber_avaliacao(self, cliente, nota):
        if nota >= 1 or nota <= 5:
            avaliacao = Avaliacao(cliente, nota)
            self.avaliacao.append(avaliacao)
 
    @property
    def media_avaliacao(self):
        if not self.avaliacao: 
            return 0.0
        soma_das_notas = sum(i.nota for i in self.avaliacao)
        quantidade_de_notas = len(self.avaliacao)
        return round(soma_das_notas, 1)

    def adicionar_no_cardapio(self, item):
        if isinstance(item, ItemCardapio):
            self.cardapio.append(item)

    def exibir_cardapio(self):
        print(f'\nCardapio do restaurante {self.nome}\n')

        for i, item in enumerate(self.avaliacao, start=1):
            if hasattr(item, 'descricao'):
                mensagem = f'{i}. Nome: {item.nome} | Preço: R${item.preco} | Descrição: {item.descricao}'
                print(mensagem)
            else:
                mensagem = f'{i}. Nome: {item.nome} | Preço: R${item.preco} | Tamanho: {item.tamanho}'
                print(mensagem)
            

        
        


    



""" FIM DA CLASSE """






