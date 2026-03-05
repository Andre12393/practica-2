import flet as ft

def main(page: ft.Page):
 page.title="contador simple"

 numero=ft.Text("0")

 def sumar(e):
  numero.value=str(int(numero.value)+1)
  page.update()

 def restar(e):
  numero.value=str(int(numero.value)-1)
  page.update()

 boton1=ft.ElevatedButton("sumar",on_click=sumar)
 boton2=ft.ElevatedButton("restar",on_click=restar)

 fila=ft.Row([boton1,boton2])

 page.add(numero)
 page.add(fila)

ft.run(main)