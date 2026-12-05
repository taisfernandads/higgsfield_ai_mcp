"""Insere o questionário oficial M-CHAT-R (PT-BR) no lugar da página 2.
Uso: python3 montar_mchat.py questionario_oficial.pdf
As páginas oficiais entram sem nenhuma alteração."""
import sys, pathlib
from pypdf import PdfReader, PdfWriter
base = pathlib.Path(__file__).with_name("M-CHAT-R-F_Dra-Tais-Fernanda.pdf")
marca, oficial = PdfReader(base), PdfReader(sys.argv[1])
out = PdfWriter()
out.add_page(marca.pages[0])                 # capa / orientações à família
for pg in oficial.pages: out.add_page(pg)    # questionário oficial, intacto
out.add_page(marca.pages[2])                 # folha de pontuação (separada)
dest = base.with_name("M-CHAT-R-F_Dra-Tais-Fernanda_COMPLETO.pdf")
out.write(dest); print("Gerado:", dest)
