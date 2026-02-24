import flet
from flet import Page, Text, TextField, ElevatedButton, Column

tarefas = []

def main(page: Page):
    page.title = "Lista de Tarefas"
    
    entrada = TextField(label="Nova Tarefa", width=300)
    lista_tarefas = Column()
    
    def adicionar(e):
        if entrada.value.strip() != "":
            tarefas.append(entrada.value)
            entrada.value = ""
            atualizar_lista()
            page.update()
    
    def atualizar_lista():
        lista_tarefas.controls.clear()
        for t in tarefas:
            lista_tarefas.controls.append(Text(t))
    
    botao = ElevatedButton("Adicionar", on_click=adicionar)
    
    page.add(entrada, botao, lista_tarefas)

flet.app(target=main)
