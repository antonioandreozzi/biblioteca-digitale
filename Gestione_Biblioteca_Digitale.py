#  GESTIONE BIBLIOTECA DIGITALE
#  Progetto Python – OOP, strutture dati, funzionalità
# PARTE 1 – Variabili e tipi di dati

titolo = "Il Signore degli Anelli"
copie = 5
prezzo = 12.99
disponibile = True

print("Titolo:", titolo)
print("Copie:", copie)
print("Prezzo:", prezzo)
print("Disponibile:", disponibile)

# PARTE 2 – Strutture dati

# Lista con 5 titoli
lista_libri = [
    "Il Signore degli Anelli",
    "Harry Potter e la Pietra Filosofale",
    "1984",
    "Il Nome della Rosa",
    "Orgoglio e Pregiudizio"
]

# Dizionario: titolo → copie disponibili
catalogo = {
    "Il Signore degli Anelli": 3,
    "Harry Potter e la Pietra Filosofale": 5,
    "1984": 2,
    "Il Nome della Rosa": 4,
    "Orgoglio e Pregiudizio": 1
}

# Insieme degli utenti registrati
utenti_registrati = {"Mario Rossi", "Lucia Bianchi", "Andrea Verdi"}

print("Lista libri:", lista_libri)
print("Catalogo:", catalogo)
print("Utenti registrati:", utenti_registrati)

# PARTE 3 – Classi e OOP

# --- Classe Libro ---
class Libro:
    def __init__(self, titolo, autore, anno, copie_disponibili):
        self.titolo = titolo
        self.autore = autore
        self.anno = anno
        self.copie_disponibili = copie_disponibili

    def info(self):
        return "Titolo: " + self.titolo + ", Autore: " + self.autore + ", Anno: " + str(self.anno) + ", Copie: " + str(self.copie_disponibili)


# --- Classe Utente ---
class Utente:
    def __init__(self, nome, eta, id_utente):
        self.nome = nome
        self.eta = eta
        self.id_utente = id_utente

    def scheda(self):
        print("Nome: " + self.nome)
        print("Eta: " + str(self.eta))
        print("ID: " + self.id_utente)


# --- Classe Prestito ---
class Prestito:
    def __init__(self, utente, libro, giorni):
        self.utente = utente
        self.libro = libro
        self.giorni = giorni

    def dettagli(self):
        print("Utente: " + self.utente.nome)
        print("Libro: " + self.libro.titolo)
        print("Giorni: " + str(self.giorni))


# --- Creo gli oggetti e li stampo ---
libro1 = Libro("Harry Potter", "J.K. Rowling", 1997, 5)
libro2 = Libro("1984", "George Orwell", 1949, 2)

utente1 = Utente("Mario Rossi", 28, "U001")
utente2 = Utente("Lucia Bianchi", 34, "U002")

prestito1 = Prestito(utente1, libro1, 14)

print(libro1.info())
print(libro2.info())
print()
utente1.scheda()
print()
prestito1.dettagli()

# PARTE 4 – Funzionalità

prestiti_effettuati = []

def presta_libro(utente, libro, giorni):
    if libro.copie_disponibili >= 1:
        libro.copie_disponibili -= 1
        nuovo_prestito = Prestito(utente, libro, giorni)
        prestiti_effettuati.append(nuovo_prestito)
        print("Prestito OK: " + libro.titolo + " -> " + utente.nome)
    else:
        print("Errore: nessuna copia disponibile di " + libro.titolo)


# --- Simulazione 3 prestiti ---
libro1 = Libro("Il Signore degli Anelli", "Tolkien", 1954, 3)
libro2 = Libro("Harry Potter", "J.K. Rowling", 1997, 1)
libro3 = Libro("1984", "George Orwell", 1949, 2)

utente1 = Utente("Mario Rossi", 28, "U001")
utente2 = Utente("Lucia Bianchi", 34, "U002")
utente3 = Utente("Andrea Verdi", 22, "U003")

presta_libro(utente1, libro1, 14)
presta_libro(utente2, libro2, 7)
presta_libro(utente3, libro2, 5)  # Harry Potter ha 1 sola copia!
presta_libro(utente3, libro3, 10)


# --- Copie aggiornate ---
print()
print("Copie disponibili aggiornate:")
print(libro1.titolo + ": " + str(libro1.copie_disponibili))
print(libro2.titolo + ": " + str(libro2.copie_disponibili))
print(libro3.titolo + ": " + str(libro3.copie_disponibili))


# --- Dettagli prestiti ---
print()
print("Dettagli prestiti:")
for prestito in prestiti_effettuati:
    prestito.dettagli()
    print()