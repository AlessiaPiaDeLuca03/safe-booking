import re   #serve per controllare se un testo segue determinate regole.
            #lo useremo per verificare username, email e password.


def validate_username(username):          #Qui stiamo creando una funzione.
                                          #Una funzione è come una piccola macchina.
                                          #Tu gli dai qualcosa.
    """
    Controlla che lo username rispetti
    le regole del progetto.
    """

    if len(username) < 3: #controlla che lo username abbia almeno 3 caratteri.
        return False, "Lo username deve contenere almeno 3 caratteri."

    pattern = r"^[A-Za-z0-9 ]+$"             #Questa è la regola che abbiamo deciso.

    if not re.match(pattern, username):    #controlla che lo username rispetti la regola.
        return False, "Lo username può contenere solo lettere, numeri e spazi."

    return True, ""



def validate_email(email):          #Qui stiamo creando una funzione per controllare le email.
    """
    Controlla che l'email abbia
    un formato valido.
    """

    pattern = r"^[^\s@]+@[^\s@]+\.[^\s@]+$"   #Questa è la regola che abbiamo deciso per le email.

    if not re.match(pattern, email):   #controlla che l'email rispetti la regola.
        return False, "Inserisci un indirizzo email valido."

    return True, ""


def validate_password(password):
    """
    Controlla che la password
    rispetti i requisiti di sicurezza.
    """

    if len(password) < 8:  #controlla che la password abbia almeno 8 caratteri.
        return False, "La password deve contenere almeno 8 caratteri."

    if not re.search(r"[A-Z]", password):  #controlla che ci sia almeno una lettera maiuscola.
        return False, "La password deve contenere almeno una lettera maiuscola."

    if not re.search(r"[a-z]", password):  #controlla che ci sia almeno una lettera minuscola.
        return False, "La password deve contenere almeno una lettera minuscola."

    if not re.search(r"\d", password):  #controlla che ci sia almeno un numero.
        return False, "La password deve contenere almeno un numero."

    if not re.search(r"[!@#$%^&*()_+=\[\]{}|:,.?\/]", password):  #controlla che ci sia almeno un simbolo.
        return False, "La password deve contenere almeno un simbolo."

    forbidden_chars = ["'", '"', ";"]  #caratteri non consentiti nella password.

    for char in forbidden_chars:  #controlla che la password non contenga caratteri non consentiti.
        if char in password:
            return False, "La password contiene caratteri non consentiti."

    if "--" in password:  #controlla che la password non contenga doppio trattino.
        return False, "La password contiene caratteri non consentiti."

    return True, ""


def validate_password_confirmation(password, confirm_password):
    """
    Verifica che password e conferma password
    siano identiche.
    """

    if password != confirm_password:    #controlla che la conferma password corrisponda alla password.
        return False, "Le password non coincidono."

    return True, ""


def normalize_username(username):
    """
    Rimuove spazi iniziali/finali
    e converte in minuscolo.
    """

    return username.strip().lower()


def normalize_email(email):
    """
    Rimuove spazi iniziali/finali
    e converte in minuscolo.
    """

    return email.strip().lower()