from flask import Flask, jsonify
import requests
import datetime

websites = [
    "https://www.matmabywalko.pl",
    "https://www.tortoplan.pl",
    "https://google.com" # Dodajemy Google jako test bazowy
]

app = Flask(__name__)

@app.route('/check')
def monitor():
    results = {}
    
    # Podszywamy się pod normalną przeglądarkę
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }

    for site in websites:
        try:
            # Dodaliśmy headers i wydłużyliśmy timeout
            response = requests.get(site, headers=headers, timeout=10)
            status = response.status_code
        except Exception as e:
            # TERAZ WYDRUKUJEMY DOKŁADNY BŁĄD W TERMINALU DOCKERA
            print(f"--- BŁĄD DLA {site} ---", flush=True)
            print(e, flush=True)
            status = "Brak połączenia"
        
        results[site] = status

        with open('logs/history.txt', 'a') as file:
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            file.write(f"[{timestamp}] {site}: {status}\n")
    
    return jsonify(results)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)