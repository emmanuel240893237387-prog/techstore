from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'cle_secrete_ecommerce'

produits = [
    {
        "id": 1,
        "nom": "iPhone 15 Pro Max",
        "categorie": "Smartphone",
        "details": "256 Go, Écran Super Retina",
        "prix": 850000,
        "image": "https://images.unsplash.com/photo-1695048133142-1a20484d2569?w=500"
    },
    {
        "id": 2,
        "nom": "Samsung Galaxy S24 Ultra",
        "categorie": "Smartphone",
        "details": "512 Go, 12 Go RAM",
        "prix": 780000,
        "image": "https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?w=500"
    },
    {
        "id": 3,
        "nom": "Lenovo ThinkPad X1 Carbon",
        "categorie": "Ordinateur",
        "details": "Intel Core i7, 16 Go RAM, 512 Go SSD",
        "prix": 650000,
        "image": "https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?w=500"
    },
    {
        "id": 4,
        "nom": "Écouteurs Sans Fil Bluetooth",
        "categorie": "Accessoire",
        "details": "Réduction de bruit, Autonomie 24h",
        "prix": 25000,
        "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500"
    }
]

commandes = []

@app.route('/')
def index():
    return render_template('index.html', articles=produits)

@app.route('/ajouter_panier/<int:produit_id>')
def ajouter_panier(produit_id):
    if 'panier' not in session:
        session['panier'] = []
    panier = session['panier']
    panier.append(produit_id)
    session['panier'] = panier
    return redirect(url_for('panier'))

@app.route('/panier')
def panier():
    ids = session.get('panier', [])
    articles_panier = [p for p in produits if p['id'] in ids]
    total = sum(p['prix'] for p in articles_panier)
    return render_template('panier.html', articles=articles_panier, total=total)

@app.route('/vider_panier')
def vider_panier():
    session.pop('panier', None)
    return redirect(url_for('index'))

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    ids = session.get('panier', [])
    articles_panier = [p for p in produits if p['id'] in ids]
    total = sum(p['prix'] for p in articles_panier)
    
    if request.method == 'POST':
        cmd_id = f"TS-{1000 + len(commandes) + 1}"
        nouvelle_cmd = {
            "id": cmd_id,
            "nom": request.form.get('nom'),
            "telephone": request.form.get('telephone'),
            "quartier": request.form.get('quartier'),
            "ville": "Lomé",
            "mode_paiement": request.form.get('mode_paiement'),
            "total": total,
            "statut": "En attente de traitement"
        }
        commandes.append(nouvelle_cmd)
        session.pop('panier', None)
        return render_template('confirmation.html', commande=nouvelle_cmd)
        
    return render_template('checkout.html', total=total)

@app.route('/suivi', methods=['GET', 'POST'])
def suivi():
    cmd_trouvee = None
    if request.method == 'POST':
        num = request.form.get('numero_commande')
        for c in commandes:
            if c['id'].upper() == num.strip().upper():
                cmd_trouvee = c
                break
    return render_template('suivi.html', commande=cmd_trouvee)

@app.route('/admin', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        if request.form.get('password') == 'admin123':
            session['admin'] = True
            return redirect(url_for('admin_dashboard'))
    return render_template('admin_login.html')

@app.route('/admin/dashboard')
def admin_dashboard():
    if not session.get('admin'):
        return redirect(url_for('admin_login'))
    ca_total = sum(c['total'] for c in commandes)
    return render_template('admin_dashboard.html', commandes=commandes, ca=ca_total)

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin', None)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
import os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

products = []

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        title = request.form.get('title')
        price = request.form.get('price')
        description = request.form.get('description')

        if title and price:
            products.append({
                'title': title,
                'price': price,
                'description': description
            })
        return redirect(url_for('home'))

    return render_template('index.html', products=products)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
