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
------------------------------------------------------------------------------------
# Validazione Username
È stata implementata una funzione dedicata alla validazione dello username.

## Controlli effettuati:
- lunghezza minima di 3 caratteri
- utilizzo esclusivo di lettere, numeri e spazi

# Motivazione:
Limitare i caratteri accettati riduce l'inserimento di dati non conformi e costituisce un primo livello di protezione dell'applicazione.
------------------------------------------------------------------------------------
# Validazione Email
È stata implementata una funzione di validazione dedicata agli indirizzi email.

## Controlli effettuati:
- presenza del simbolo @
- presenza del dominio
- presenza dell'estensione finale

## Motivazione:
Bloccare indirizzi chiaramente non validi prima del salvataggio nel database migliora la qualità dei dati e l'affidabilità dell'applicazione.
--------------------------------------------------------------------------------------
# Validazione Password
La password viene validata lato server prima del salvataggio.

## Requisiti:
- minimo 8 caratteri
- almeno una lettera maiuscola
- almeno una lettera minuscola
- almeno un numero
- almeno un simbolo

### Sono stati esclusi alcuni caratteri e sequenze considerate rischiose nell'ottica della prevenzione degli input malevoli:
- '
- "
- ;

## Motivazione:
L'obiettivo è aumentare la robustezza delle credenziali e ridurre il rischio derivante da input potenzialmente pericolosi.
-----------------------------------------------------------------------------------------
# Verifica Conferma Password
È stato implementato un controllo che confronta password e conferma_password.

## Motivazione:
Ridurre errori di digitazione durante la registrazione ed evitare la creazione di account con credenziali non correttamente inserite dall'utente.
-----------------------------------------------------------------------------------------

# Normalizzazione Input
Per garantire uniformità dei dati archiviati nel database è stata implementata una fase di normalizzazione.

## Operazioni effettuate:
- rimozione degli spazi iniziali e finali
- conversione in minuscolo di username ed email
La password non viene alterata per preservare esattamente il valore scelto dall'utente.
----------------------------------------------------------------------------------------

# Protezione CSRF
È stata implementata una funzione di generazione dei token CSRF.

## Tecnologia utilizzata:
- secrets.token_hex(32)

Ogni token viene memorizzato nella sessione dell'utente e sarà utilizzato per verificare la provenienza delle richieste POST.
----------------------------------------------------------------------------------------

# Verifica CSRF

## Il controllo dei token CSRF viene eseguito tramite:
hmac.compare_digest()
invece dell'operatore ==.

## Motivazione:
L'utilizzo di compare_digest riduce il rischio di timing attack sul confronto delle stringhe.
---------------------------------------------------------------------------------------

# Form Registrazione
È stato realizzato il form HTML della registrazione.

Per rispettare il requisito di sicurezza CSRF è stato inserito un campo hidden contenente il token generato lato server.