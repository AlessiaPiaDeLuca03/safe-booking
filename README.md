# Safe Booking
## Applicazione web sicura sviluppata con Flask.

### Obiettivo
Realizzare un sistema di autenticazione e gestione prenotazioni rispettando le principali pratiche di sicurezza web:

- autenticazione utenti
- autorizzazione tramite ruoli
- protezione CSRF
- protezione SQL Injection
- protezione XSS
- rate limiting
- controllo ownership delle risorse
- Tecnologie utilizzate
- Python
- Flask
- SQLite
- Jinja2
- HTML
- CSS
- Struttura del progetto
## auth
Gestione registrazione, login e logout.

## main
Gestione home page, profilo e prenotazioni.

## admin
Dashboard amministrativa.

## Installazione
Creare ambiente virtuale:

python -m venv venv
-----------------------------------------------------------------
# Organizzazione del Progetto
L'applicazione è organizzata tramite Blueprint Flask.

## auth
Autenticazione degli utenti.

## main
Funzionalità generali e profilo utente.

## admin
Dashboard e funzionalità riservate agli amministratori.

Questa struttura facilita la manutenzione e l'espansione futura del progetto.
----------------------------------------------------------------------
## Prima Route
È stata implementata una prima route "/" di test per verificare il corretto funzionamento dell'applicazione Flask e del sistema Blueprint.
-------------------------------------------------------------------------
# Database
L'applicazione utilizza SQLite come database relazionale.

Tabelle previste:

- roles
- users
- bookings

### Relazioni:

roles -> users

users -> bookings

Le relazioni permettono di implementare ruoli, autorizzazioni e controllo ownership delle risorse.
----------------------------------------------------------------------------------------------------

# Punto 2 - Database Relazionale
È stato scelto SQLite come database.

Motivazione:

- semplicità di utilizzo
- nessun server aggiuntivo richiesto
- adatto ad applicazioni didattiche Flask

### Tabelle previste
- roles
Contiene i ruoli dell'applicazione.

- users
Contiene gli utenti registrati.

- bookings
Contiene le prenotazioni create dagli utenti.

### Relazioni
roles -> users
users -> bookings

# Database Relazionale
Sono state implementate tre tabelle:

## roles
Contiene i ruoli dell'applicazione.

## users
Contiene gli utenti registrati.

## bookings
Contiene le prenotazioni.

## Relazioni
roles -> users
users -> bookings

--------------------------------------------------------------------
# Template
È stato utilizzato il sistema di template Jinja2.

### Template principali
- base.html
- index.html
- register.html
- login.html
- profile.html
- admin-dashboard.html

### Componenti
- navbar.html
- footer.html

### Vantaggi
- riutilizzo del codice
- maggiore manutenibilità
- struttura uniforme dell'interfaccia
--------------------------------------------------------------------------------
## Sicurezza
Per motivi didattici non vengono utilizzate estensioni come Flask-WTF.
La validazione dei dati e la protezione CSRF sono implementate manualmente.
---------------------------------------------------------------------------------
# Validazione Username
Lo username viene validato lato server.

## Regole:
- minimo 3 caratteri
- lettere consentite
- numeri consentiti
- spazi consentiti
---------------------------------------------------------------------------------
# Validazione Email
L'applicazione verifica il formato dell'indirizzo email tramite espressione regolare.

## Esempio formato valido:
utente@email.com
---------------------------------------------------------------------------------
# Validazione Password
## Regole implementate:
- minimo 8 caratteri
- almeno una lettera maiuscola
- almeno una lettera minuscola
- almeno un numero
- almeno un simbolo

## Caratteri non consentiti:
- '
- "
- ;
----------------------------------------------------------------------------------
# Conferma Password
Durante la registrazione l'utente deve inserire due volte la password.
L'applicazione verifica che i due valori coincidano prima del salvataggio.
----------------------------------------------------------------------------------

## Normalizzazione Input

Prima della validazione e del salvataggio:
- username -> strip() + lower()
- email -> strip() + lower()
Le password non vengono modificate.
----------------------------------------------------------------------------------

# Protezione CSRF

## Implementata la generazione manuale del token CSRF tramite:
- secrets.token_hex(32)

Il token viene salvato nella sessione utente.
----------------------------------------------------------------------------------

# Verifica CSRF
## Il token inviato dal form viene confrontato con quello salvato nella sessione utilizzando:
hmac.compare_digest()
per ridurre il rischio di timing attack.
----------------------------------------------------------------------------------
# Form Registrazione

## Implementato il form di registrazione con:
- username
- email
- password
- conferma password
Il form include un token CSRF nascosto.