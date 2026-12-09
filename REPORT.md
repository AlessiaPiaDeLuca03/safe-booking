# REPORT SAFE-BOOKING

## Sezione 1 - Setup Ambiente

### Repository Git

Creato repository Git locale.

Creato branch di sviluppo "dev".

Motivazione:
evitare modifiche dirette sul branch main.

---

### Ambiente Virtuale

Creato ambiente virtuale Python tramite venv.

Motivazione:
isolare le dipendenze del progetto dal sistema operativo.

---

### Variabili Ambiente

Utilizzato file .env.

Motivazione:
evitare la pubblicazione di dati sensibili su GitHub.

---

### File .gitignore

Esclusi:

- venv/
- .env
- __pycache__/
- database SQLite

Motivazione:
evitare il caricamento di file inutili o sensibili.


## Punto 2 - Architettura del Progetto
### Blueprint
Sono state create tre Blueprint principali:

- auth
- main
- admin
### auth
Gestisce registrazione, login e logout.

### main
Gestisce le funzionalità dell'utente.

### admin
Gestisce le funzionalità amministrative.

### Motivazione
La separazione in Blueprint permette di organizzare il codice in moduli indipendenti e riduce la complessità dell'applicazione.

-------------------------------------------------------------------------------------------------------------------------------------
# Application Factory
Implementata la funzione create_app().
### Motivazione: centralizzare la configurazione dell'applicazione.

# Prima Blueprint
Creata Blueprint main.

Creata route "/".

### Test eseguito:

apertura della pagina principale tramite browser.

### Esito:

✅ Superato.

--------------------------------------------------------------------------------------------------
# Progettazione Database
## Tabelle implementate:

### roles
Contiene i ruoli admin e user.

### users
Contiene username, email, password hash e ruolo.

### bookings
Contiene le prenotazioni create dagli utenti.

### Sicurezza
Le password non verranno salvate in chiaro ma tramite hashing.
Le relazioni sono gestite tramite foreign key.
----------------------------------------------------------------------------------------

# Template e Componenti
Sono stati creati:

- base.html
- index.html
- register.html
- login.html
- profile.html
- admin-dashboard.html

## Componenti riutilizzabili:
- navbar.html
- footer.html

## Motivazione:
ridurre la duplicazione del codice HTML e centralizzare gli elementi comuni dell'interfaccia.
-----------------------------------------------------------------------------------------------
# Template Jinja2
### Implementati:

- base.html
- index.html
- register.html
- login.html
- profile.html
- admin-dashboard.html

## Componenti Riutilizzabili
### Implementati:

- navbar.html
- footer.html
Scelta effettuata per evitare duplicazione del codice HTML.

## Flash Messages
La gestione dei messaggi flash è centralizzata in base.html.

## Motivazione:
tutte le pagine mostrano automaticamente messaggi di successo, errore o avviso.
------------------------------------------------------------------------------------
## Scelte Architetturali
Non è stato utilizzato Flask-WTF.

### La gestione:
- CSRF
- validazione input
verrà implementata manualmente.

### Motivazione:
comprendere il funzionamento interno dei meccanismi di sicurezza.


--------------------------------------------------------------------------------------------
## Versionamento
Creato primo commit del progetto.

### Contenuto:
- setup ambiente
- blueprint
- database relazionale
- template iniziali

Codice salvato sul repository GitHub nel branch di sviluppo.