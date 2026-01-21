import pandas as pd
import os
from tqdm import tqdm

def dividir_csv_em_excel(csv_file, output_dir):
    
    delimitador = ";"
    df = pd.read_csv(csv_file, delimiter=delimitador, encoding='utf-8')
    
    os.makedirs(output_dir, exist_ok=True)
    
    max_colunas_excel = 1048575
    
    total_partes = -(-len(df) // max_colunas_excel) 
    
    for parte_num in tqdm(range(total_partes), desc="Gerando arquivos Excel", unit="arquivo"):
        inicio = parte_num * max_colunas_excel
        fim = inicio + max_colunas_excel
        parte = df.iloc[inicio:fim]
        
        output_file = os.path.join(output_dir, f"Lote_{parte_num+1}.xlsx")
        
        parte.to_excel(output_file, index=False, engine="openpyxl")
    
    print("Todos os arquivos foram gerados com sucesso!")

dividir_csv_em_excel(
    r"",
    r""
)