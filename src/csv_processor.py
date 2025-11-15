import pandas as pd

class CSVProcessor:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.df = None

    def carregar_csv(self):
        self.df = pd.read_csv(self.file_path)

    def filtrar_csv(self, coluna: str, atributo: str):
        return self.df[self.df[coluna] == atributo]
    

arq_csv = 'data/vendas_proj.csv'
filtro = 'estado'
estado = 'SP'

arq_csv = CSVProcessor()