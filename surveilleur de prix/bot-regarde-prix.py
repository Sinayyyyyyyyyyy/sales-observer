import requests
from bs4 import BeautifulSoup
import tkinter as tk
from tkinter import ttk 
#open("url.txt", "w").close()
#url ="https://www.snipes.com/fr-fr/p/adidas-originals-samba-xlg-gs-noir-93365"
def recup_site(url, label_connexion):
    if url== "":
        label_connexion.config(text="Pas d'url renseignée")
        return None
    elif not url.startswith("http"):
        label_connexion.config(text="URL invalide")
        return None
    else:
        r = requests.get(url)
        if r.status_code==200:
            label_connexion.config(text="Connexion réussie")
            return r.content
        else:
            label_connexion.config(text="Erreur de connexion : " + str(r.status_code))
            return None

def fermer():
    with open("url.txt", "w") as f:
        for tab_id in notebook.tabs():
            frame = notebook.nametowidget(tab_id)
            for widget in frame.winfo_children():
                if isinstance(widget, tk.Entry):
                    url = widget.get()
                    if url:
                        f.write(url + "\n")
    fenetre.destroy()



def prix_discount(soup):
    element = soup.find('span', {'data-id': 'selling-price'})
    if element:
        # Vérifie si l'article est soldé
        if 'sale' in element.get('class', []):
            sr_only = element.find('span', class_='sr-only')
            if sr_only:
                sr_only.decompose()
            return element.get_text(strip=True)
        else:
            return "l'article n'est pas soldé"
    return "Prix non trouvé"

def prix_base(soup):
    element2 = soup.find('del', class_= 'strikeout')
    if element2:
        # Supprime le span "Prix" et récupère le reste
        sr_only = element2.find('span', class_='sr-only')
        if sr_only:
            sr_only.decompose()
            return element2.get_text()
    else :
        element2 = soup.find('span', class_= 'price')
        sr_only = element2.find('span', class_='sr-only')
        if sr_only:
            sr_only.decompose()
            return element2.get_text()

def lancer_recherche(saisie_texte, label_connexion, label_discount, label_base):
    url = saisie_texte.get()  # récupère l'URL au moment du clic
    contenu = recup_site(url, label_connexion)
    if contenu:
        soup = BeautifulSoup(contenu, 'html.parser')
        label_discount.config(text="Prix soldé : " + prix_discount(soup))
        label_base.config(text="Prix original : " + prix_base(soup))
fenetre = tk.Tk()
notebook = ttk.Notebook(fenetre)
notebook.pack()

a = 0
def recharger_les_onglets():
    with open("url.txt", "a") as f:
        f.write("")  # Crée le fichier s'il n'existe pas
    with open("url.txt", "r") as f:    
        contenu = [ligne.strip() for ligne in f.readlines()]
        for i in range (len(contenu)):
            creer_onglet2(contenu[i])
























def creer_onglet2(contenu):
    global a
    a+=1
    frame1 = tk.Frame(notebook)
    notebook.add(frame1, text="Onglet " + str(a))  # ajoute un onglet
    label_instr = tk.Label(frame1, text="Entrez l'URL du produit :")
    label_instr.pack()
    saisie_texte = tk.Entry(frame1, width=50)
    saisie_texte.insert(0, contenu)  # Insère l'URL dans le champ de saisie
    saisie_texte.pack()
    label_connexion = tk.Label(frame1, text = "")
    label_connexion.pack()
    label_discount = tk.Label(frame1, text="Prix soldé : ")
    label_base = tk.Label(frame1, text="Prix original : ")
    label_discount.pack()
    label_base.pack()
    lancer_recherche(saisie_texte, label_connexion, label_discount, label_base)
    
    bouton = tk.Button (frame1, text = "creer un nouvel onglet", command = lambda : creer_onglet())
    bouton.pack()




def creer_onglet():
    global a
    a+=1
    frame1 = tk.Frame(notebook)
    notebook.add(frame1, text="Onglet " + str(a))  # ajoute un onglet
    label_instr = tk.Label(frame1, text="Entrez l'URL du produit :")
    label_instr.pack()
    saisie_texte = tk.Entry(frame1, width=50)
    saisie_texte.pack()
    label_connexion = tk.Label(frame1, text = "")
    label_connexion.pack()
    label_discount = tk.Label(frame1, text="Prix soldé : ")
    label_base = tk.Label(frame1, text="Prix original : ")
    label_discount.pack()
    label_base.pack()
    bouton = tk.Button (frame1, text = "verifier le prix", command = lambda : lancer_recherche(saisie_texte, label_connexion, label_discount, label_base))
    bouton.pack()
    bouton = tk.Button (frame1, text = "creer un nouvel onglet", command = lambda : creer_onglet())
    bouton.pack()


fenetre.title("Sale_watcher")
fenetre.geometry("1280x720")
recharger_les_onglets()
creer_onglet()


fenetre.protocol("WM_DELETE_WINDOW", fermer)
fenetre.mainloop()
###recharger directement les onglets déjà créés à l'ouverture du programme, en lisant les URL depuis un fichier texte.
###VERIFIER SI L'ARTICLE EST ENCORE SOLDÉ, ET AFFICHER LE PRIX ACTUEL À LA PLACE DU PRIX SOLDÉ SI CE N'EST PLUS LE CAS.