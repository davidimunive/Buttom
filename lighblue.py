import tkinter as tk
from tkinter import messagebox

def mostrar_messagebox():
    messagebox.showinfo("Información", "Este es un mensaje de información.")
    messagebox.showwarning("Advertencia", "Este es un mensaje de advertencia.")
    messagebox.showerror("Error", "Este es un mensaje de error.")
    respuesta = messagebox.askyesno("Pregunta", "¿Te gusta Tkinter?")
    if respuesta:
        messagebox.showinfo("Respuesta", "¡Genial! Te gusta Tkinter.")
    else:
        messagebox.showinfo("Respuesta", "Oh, tal vez prefieras otra librería.")
    respuesta = messagebox.askokcancel("Confirmación", "¿Deseas continuar")
    if respuesta:
        messagebox.showinfo("Respuesta", "Has elegido continuar.")
    else:
        messagebox.showinfo("Respuesta", "Has elegido cancelar.")

root = tk.Tk()
root.title("Ejemplo de Messagebox")
root.geometry("300x400")
root.config(bg="orange")

boton = tk.Button(root, text="Mostrar Messagebox", command=mostrar_messagebox)
boton.pack(pady=20)

root.mainloop()
