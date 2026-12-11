import secrets    #modulo per generare valori casuali sicuri.
import hmac       #modulo per confrontare i token in modo sicuro.

from flask import session    #Ci servirà per conservare il token CSRF.

def generate_csrf_token():
    """
    Genera un token CSRF casuale
    e lo salva nella sessione.
    """

    token = secrets.token_hex(32)

    session["csrf_token"] = token    #salva il token nella sessione.

    return token    #restituisce il token generato.

def verify_csrf_token(submitted_token):
    """
    Verifica che il token inviato
    dal form sia identico a quello
    salvato nella sessione.
    """

    expected_token = session.get("csrf_token")    #recupera il token CSRF salvato nella sessione.

    if not expected_token:
        return False    #se non c'è token CSRF nella sessione, la verifica fallisce.

    return hmac.compare_digest(
        submitted_token,
        expected_token
    )    #confronta in modo sicuro il token inviato con quello salvato nella sessione.
