from pymongo import MongoClient
from datetime import datetime

#I.  Connectez-vous à la base ecommerceDB
def connecter():
    client = MongoClient('mongodb://localhost:27017/')
    db = client['tp8']
    print("Connexion réussie!")
    return db
#1. Créez une commande
def creer_commandes(db):

    nom_client = input("Nom du client:")
    nom_produit = input("Nom du produit:")
    quantite = int(input("Quantité:"))

    client = db.clients.find_one({"nom": nom_client})
    produit = db.produits.find_one({"nom": nom_produit})

    if not client:
        print("Client non trouvé")
        return
    if not produit:
        print("Produit non trouvé")
        return
    montant = produit['prix']* quantite

    commande = {
        "client_nom":client['nom'],
        "produits":[{
            "nom": produit['nom'],
            "quantite": quantite,
            "prix": produit['prix']
        }],
        "date_commande": datetime.now(),
        "statut": "en cours",
        "montant_total": montant
    }
    db.commandes.insert_one(commande)
    print("Commande créée!")
#2. Affichez tous les produits de la collection produits
def afficher_produits(db):
    produits = db.produits.find()

    for p in produits: print(f"Nom: {p['nom']}, Prix: {p['prix']} DH, Stock: {p['stock']}")
#3. Recherchez toutes les commandes d’un client spécifique (saisi par l’utilisateur)
def rechercher_commandes(db):
    nom = input("Nom du client:")
    commandes= db.commandes.find({"client": nom})

    for c in commandes:
        print(f"Date: {c['date_commande']}, Statut: {c['statut']}, Montant: {c['montant_total']} DH")
#4. Recherchez les commandes ayant le statut : livrée. 
def commandes_livrees(db):
    commandes = db.commandes.find({"statut": "livrée"})

    for c in commandes:
        print(f"Client: {c['client_nom']}, Montant: {c['montant_total']} DH")
#5. Mettez à jour un produit choisi par son nom.
def mettre_a_jour_produit(db):
    nom = input("Nom du produit:")
    nouveau_prix = float(input("Nouveau prix:"))

    db.produits.update_one({"nom": nom}, {"$set": {"prix": nouveau_prix}})
    print("Produit mis à jour")
#6. Ajoutez un nouveau champ disponible pour tous les produits ayant une valeur par défaut true.
def ajouter_disponible(db):
    db.produits.update_many({}, {"$set": {"disponible": True}})
    print("Champ disponible ajouté")
#7. Supprimez une commande en fonction du produit et du client
def supprimer_commande(db):
    nom_client = input("Nom du client :")
    nom_produit = input("Nom du produit :")

    db.commandes.delete_one({
        "client_nom": nom_client,
        "produit_nom": nom_produit
    })
    print("Commande supprimée!")
#8. Supprimez tous les commandes d’un client donné.
def supprimer_commandes_client(db):

    nom = input("Nom du client :")

    db.commandes.delete_many({"client": nom})
    print("commandes supprimées")
#9. Affichez les commandes triées par date de la commande (du plus récent au plus ancien)
def trier_commandes(db):
    commandes = db.commandes.find().sort("date_commande", -1)

    for c in commandes: print(f"Client: {c['client']}, Date: {c['date_commande']}")
#10. Affichez seulement les produits disponibles
def produits_disponibles(db):
    
    produits = db.produits.find({"disponible": True})
    
    for p in produits:
        print(f"Nom: {p['nom']}, Prix: {p['prix']} DH")
#11. le menu
def menu():
    db = connecter()
    while True: 
        print("\n===== MENU =====")
        print("1. Ajouter une commande")
        print("2. Afficher tous les produits")
        print("3. Afficher tous produits disponibles")
        print("4. Rechercher commande par client")
        print("5. Mettre à jour un produit")
        print("6. Supprimer une commande")
        print("7. Supprimer commandes d'un client")
        print("8. Afficher produits disponibles")
        print("9. Trier commandes par date")
        print("10. Quitter")
        
        choix = input("Choix:")

        if choix == "1":
            creer_commandes(db)
        elif choix == "2":
            afficher_produits(db)
        elif choix == "3":
            produits_disponibles(db)
        elif choix == "4":
            rechercher_commandes(db)
        elif choix == "5":
            mettre_a_jour_produit(db)
        elif choix == "6":
            supprimer_commande(db)
        elif choix == "7":
            supprimer_commandes_client(db)
        elif choix == "8":
            produits_disponibles(db)
        elif choix == "9":
            trier_commandes(db)
        elif choix == "10":
            print("Au revoir!")
            break
        else:
            print("Choix invalide!")
if __name__ == "__main__":
    menu()