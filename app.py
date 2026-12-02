from pathlib import Path
import shutil
import tkinter as tk
from tkinter import messagebox

pasta = Path.home() / "Downloads"

categorias = {
    ".heic": "Imagens",
    ".jpeg": "Imagens",
    ".jpg": "Imagens",
    ".png": "Imagens",
    ".pdf": "PDFs",
    ".docx": "Documentos",
    ".txt": "Documentos",
    ".mp3": "Áudios",
    ".zip": "Compactados",
    ".rar": "Compactados",
    ".exe": "Executaveis",
    ".csv": "Planilhas",
    ".xlsx": "Planilhas",
    ".jar": "Outros",
    ".doc": "Documentos",
}

for arquivo in pasta.iterdir():
    if not arquivo.is_file():
        continue
    extensao = arquivo.suffix.lower()
    if extensao not in categorias:
        continue
    destino = pasta / categorias[extensao]
    destino.mkdir(exist_ok=True)
    shutil.move(
        str(arquivo),
        str(destino / arquivo.name)
    )
    print(f"{arquivo.name} --- {destino.name}")

messagebox.showinfo("Sucesso", "Automação rodou perfeitamente")