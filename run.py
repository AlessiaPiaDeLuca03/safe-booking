from app import create_app                 #vai nella cartella app e prendi la funzione create_app()

app = create_app()                         #crea la tua applicazione Flask

if __name__ == "__main__":                 #se avvio questo file direttamente...
    app.run(debug=True)                    #avvia il server Flask.