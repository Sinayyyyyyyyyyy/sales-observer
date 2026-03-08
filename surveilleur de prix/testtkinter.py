import tkinter as tk
from tkinter import ttk
fenetre = tk.Tk()
fenetre.title("Sale_watcher")
fenetre.geometry("1280x720")
notebook = ttk.Notebook(fenetre)
notebook.pack()

frame1 = tk.Frame(notebook)
frame2 = tk.Frame(notebook)
progress = ttk.Progressbar(frame2, length=200)#premier argument : l'onglet ou il doit être placé
progress.pack()
notebook.add(frame1, text="Onglet 1")  # ajoute un onglet
notebook.add(frame2, text="Onglet 2")  # ajoute un onglet
label1 = tk.Label(frame1, text="Contenu de l'onglet 1")
label1.pack()
fenetre.mainloop()
a = 'ggfgfg'
for i in range(5)   :
    b=a+str(i)
    print(b)