from tkinter import *
from random import randint, seed

# Erzeugung des Fensters
tkFenster = Tk()
tkFenster.title("chuck a luck v0.5")
tkFenster.geometry("475x150")

# Vorinitialisierung
tkFenster.update_idletasks()
fensterBreite = tkFenster.winfo_width()
seed()

# Globale Variablen
imEinsatz = 0
wuerfelZahlen = [1, 2, 3]
zaehler = 0

# Button funktionen
def Button_Einsatz_Click():
    # Verwaltung der Daten
    global imEinsatz
    konto = int(labelKonto.cget('text'))
    # Verarbeitung der Daten
    if (konto > 0):
        # Einzatz wegnehmen
        konto -= 1
        imEinsatz += 1
        # State wechslen
        if zaehler <= 1:
            buttonEinsatz.config(state=DISABLED)
            buttonWuerfeln.config(state=NORMAL)
    # Anzeige der Daten
    labelKonto.config(text=str(konto))
    # State
    if zaehler <= 1:
        buttonZaehlen.config(state=DISABLED)

def Button_Wuerfeln_Click():
    # Verarbeitung der Daten
    global imEinsatz
    global wuerfelZahlen
    wuerfel1 = randint(1, 6)
    wuerfel2 = randint(1, 6)
    wuerfel3 = randint(1, 6)
    # Verwaltung und Anzeige der Daten
    wuerfelZahlen[0] = wuerfel1
    labelWuerfelBild1.config(image=imageListe[wuerfel1-1])
    wuerfelZahlen[1] = wuerfel2
    labelWuerfelBild2.config(image=imageListe[wuerfel2-1])
    wuerfelZahlen[2] = wuerfel3
    labelWuerfelBild3.config(image=imageListe[wuerfel3-1])
    # State wechseln
    if zaehler <= 1:
        buttonWuerfeln.config(state=DISABLED)
        for r in radiobuttons:
            r.config(state=DISABLED)
        labelWuerfelBild1.config(state=DISABLED)
        labelWuerfelBild2.config(state=DISABLED)
        labelWuerfelBild3.config(state=DISABLED)
        buttonAuszahlen.config(state=NORMAL)

def Button_Auszahlen_Click():
    # Verwaltung der Daten
    global imEinsatz, wuerfelZahlen
    zahl = int(spielzahl.get())
    konto = int(labelKonto.cget("text"))
    # Verarbeitung der Daten
    gewinn = 0
    for i in range(1, imEinsatz+1):
        if zahl in wuerfelZahlen:
            gewinn += 1
        for wuerfelZahl in wuerfelZahlen:
            if wuerfelZahl == zahl:
                gewinn += 1
        imEinsatz -= 1
    konto += gewinn
    # Anzeige der Steigung
    if gewinn > 0:
        canvasKonto.itemconfigure(id_pfeilnachoben, fill="black")
        canvasKonto.itemconfigure(id_pfeilnachunten, fill="#FFCFC9")
    else:
        canvasKonto.itemconfigure(id_pfeilnachoben, fill="#FFCFC9")
        canvasKonto.itemconfigure(id_pfeilnachunten, fill="black")
    # Anzeige der Daten
    labelKonto.config(text=str(konto))
    # State wechseln
    if zaehler <= 1:
        buttonAuszahlen.config(state=DISABLED)
        for r in radiobuttons:
            r.config(state=NORMAL)
        buttonEinsatz.config(state=NORMAL)
        labelWuerfelBild1.config(state=NORMAL)
        labelWuerfelBild2.config(state=NORMAL)
        labelWuerfelBild3.config(state=NORMAL)
        buttonZaehlen.config(state=NORMAL)

def Button_Wuerfel1_Click(event):
    # Verarbeitung der Daten
    global wuerfelZahlen
    wuerfel = randint(1, 6)
    # Verwaltung und Anzeige der Daten
    wuerfelZahlen[0] = wuerfel
    labelWuerfelBild1.config(image=imageListe[wuerfel-1])
    print(0)
def Button_Wuerfel2_Click(event):
    # Verarbeitung der Daten
    global wuerfelZahlen
    wuerfel = randint(1, 6)
    # Verwaltung und Anzeige der Daten
    wuerfelZahlen[1] = wuerfel
    labelWuerfelBild2.config(image=imageListe[wuerfel-1])
    print(1)
def Button_Wuerfel3_Click(event):
    # Verarbeitung der Daten
    global wuerfelZahlen
    wuerfel = randint(1, 6)
    # Verwaltung und Anzeige der Daten
    wuerfelZahlen[2] = wuerfel
    labelWuerfelBild3.config(image=imageListe[wuerfel-1])
    print(2)

def Button_Zaehler_Click():
    global zaehler
    zaehler = int(entryZaehler.get())
    
    if zaehler > 0:
        buttonZaehlen.config(state=DISABLED)
        entryZaehler.config(state=DISABLED)

        buttonEinsatz.config(state=DISABLED)

        buttonAuszahlen.config(state=DISABLED)
        for r in radiobuttons:
            r.config(state=DISABLED)
        
        labelWuerfelBild1.config(state=DISABLED)
        labelWuerfelBild2.config(state=DISABLED)
        labelWuerfelBild3.config(state=DISABLED)

        buttonWuerfeln.config(state=DISABLED)

        Auto_Spielen()

def Auto_Spielen():
    global zaehler

    if zaehler > 0:
        Button_Einsatz_Click()
        spielzahl.set(randint(1, 6))
        Button_Wuerfeln_Click()
        Button_Auszahlen_Click()
        zaehler -= 1
        entryZaehler.delete(0, END)
        entryZaehler.insert(0, str(zaehler))
        
        tkFenster.after(100, Auto_Spielen)
    else:
        entryZaehler.config(state=NORMAL)
        buttonZaehlen.config(state=NORMAL)

# Label Überschrift allgemein für das Spiel
labelUeberschrift = Label(
    master=tkFenster,
    text="chuck a luck",
    foreground="white",
    font="Arial 16",
    background="#889E9D"
)
labelUeberschrift.place(x=10, y=5, width=fensterBreite-20, height=30)


# Leinwand Konto
canvasKonto = Canvas(master=tkFenster,
                background="#FFCFC9")
canvasKonto.place(x=10, y=38, width=112, height=104)
id_pfeilnachunten = canvasKonto.create_line(20, 40, 20, 60, arrow=LAST, fill="#FFCFC9")
id_pfeilnachoben  = canvasKonto.create_line(90, 60, 90, 40, arrow=LAST, fill="#FFCFC9")
# Label mit Überschrift für das Konto
labelUeberschriftKonto = Label(
    master=canvasKonto,
    text="Konto",
    background="white"
)
labelUeberschriftKonto.place(x=5, y=7, width=100, height=20)
# Label für den Kontostand
labelKonto = Label(
    master=canvasKonto,
    text="100",
    background="white"
)
labelKonto.place(x=40, y=37, width=30, height=30)
# Button zum Auswerten
buttonEinsatz = Button(
    master=canvasKonto,
    text="Einsatz zahlen",
    command=Button_Einsatz_Click
)
buttonEinsatz.place(x=5, y=77, width=100, height=20)


# Rahmen Zahl
frameZahl = Frame(
    master=tkFenster,
    background="#D5E88F"
)
frameZahl.place(x=125, y=40, width=110, height=100)
# Label mit Überschrift für die Zahl
labelUeberschriftZahl = Label(
    master=frameZahl,
    text="Zahl",
    background="white"
)
labelUeberschriftZahl.place(x=5, y=5, width=100, height=20)
# Radiobuttons für die Zahl
spielzahl = IntVar(None, 1)
radiobuttons = []
for i in range(6):
    radiobutton = Radiobutton(
        master=frameZahl,
        text=str(i+1),
        value=i+1,
        variable=spielzahl
    )
    radiobutton.place(
        x=[5, 40, 75][i % 3], y=[30, 50][i//3],
        width=30, height=18
    )
    radiobuttons.append(radiobutton)
# Button zum Auszahlen
buttonAuszahlen = Button(master=frameZahl,
                         text="Gewinn auszahlen",
                         command=Button_Auszahlen_Click
                         )
buttonAuszahlen.place(x=5, y=75, width=100, height=20)
buttonAuszahlen.config(state=DISABLED)


# Rahmen Wuerfeln
frameWuerfeln = Frame(
    master=tkFenster,
    background="#FBD975"
)
frameWuerfeln.place(x=240, y=40, width=110, height=100)
# Label mit Überschrift für die Wuerfeln
labelUeberschriftWuerfeln = Label(
    master=frameWuerfeln,
    text="Würfeln",
    background="white"
)
labelUeberschriftWuerfeln.place(x=5, y=5, width=100, height=20)
# Bilder
imageListe = [
    PhotoImage(file="w1.gif"),
    PhotoImage(file="w2.gif"),
    PhotoImage(file="w3.gif"),
    PhotoImage(file="w4.gif"),
    PhotoImage(file="w5.gif"),
    PhotoImage(file="w6.gif")
]
# Label Würfel Bilder
labelWuerfelBild1 = Label(master=frameWuerfeln, image=imageListe[0])
labelWuerfelBild1.bind("<Double-Button-1>", Button_Wuerfel1_Click)
labelWuerfelBild1.place(x=5, y=35, width=30, height=30)
labelWuerfelBild2 = Label(master=frameWuerfeln, image=imageListe[1])
labelWuerfelBild2.bind("<Double-Button-1>", Button_Wuerfel2_Click)
labelWuerfelBild2.place(x=40, y=35, width=30, height=30)
labelWuerfelBild3 = Label(master=frameWuerfeln, image=imageListe[2])
labelWuerfelBild3.bind("<Double-Button-1>", Button_Wuerfel3_Click)
labelWuerfelBild3.place(x=75, y=35, width=30, height=30)
# Button zum Wuerfeln
buttonWuerfeln = Button(
    master=frameWuerfeln,
    text="Würfel werfen",
    command=Button_Wuerfeln_Click
)
buttonWuerfeln.place(x=5, y=75, width=100, height=20)
buttonWuerfeln.config(state=DISABLED)

# Rahmen Zähler
frameZaehler = Frame(master=tkFenster,
                     background="#BDE2F3")
frameZaehler.place(x=355, y=40, width=110, height=100)
# Label mit Überschrift für den Zähler
labelUeberschriftZaehler = Label(master=frameZaehler,
                                 text="Zähler",
                                 background="white")
labelUeberschriftZaehler.place(x=5, y=5, width=100, height=20)
# Eingabefeld für den Zähler
entryZaehler = Entry(master=frameZaehler,
                     background="white")
entryZaehler.insert(0, "0")
entryZaehler.place(x=40, y=35, width=30, height=30)
# Button zum Einzahlen
buttonZaehlen = Button(master=frameZaehler,
                       text="Spiele durchführen",
                       command=Button_Zaehler_Click)
buttonZaehlen.place(x=5, y=75, width=100, height=20)


# Aktivierung des Fensters
tkFenster.mainloop()
