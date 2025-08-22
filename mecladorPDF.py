import PyPDF2
import os

'''
Ferramenta para mesclar os PDF's
'''
merger = PyPDF2.PdfMerger()


'''
- Lista os PDF's que estão dentro da pasta aquivos
- Organiza-os
'''
lista_arquivos = os.listdir("arquivos")
lista_arquivos.sort()

'''
- Percorre cada arquivo na pasta
- escolhe somente arquivos PDF
- Arquivos adicionados ao mesclador
'''
for arquivo in lista_arquivos:
    if ".pdf" in arquivo:
        merger.append(f"arquivos/{arquivo}")

'''
Escreve o Arquivo final no formato PDF
'''
merger.write("PDF Final.pdf")
