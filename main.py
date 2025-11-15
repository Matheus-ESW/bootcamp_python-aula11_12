from src.csv_processor import CSVProcessor

path_arq_csv = 'data/vendas_proj.csv'
filtro = ['estado', 'preco']
estado = ['SP', '11,23']

arq_csv = CSVProcessor(path_arq_csv)
arq_csv.carregar_csv()
print(arq_csv.filtrar_csv(filtro, estado))