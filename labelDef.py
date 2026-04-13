import json
import os
def charger_catalogue(cataloque):
    with open(cataloque, "r", encoding="utf-8") as f:
        return json.load(f)
def sauvegarder_catalogue(data, cataloque):
    with open(cataloque, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
def lister_artistes(cataloque):
    for artiste in cataloque:
        print(f"ID: {artiste['id']} | Nom: {artiste['nom']} | Genre: {artiste['genre']} | Pays: {artiste['pays']} | Albums: {len(artiste['albums'])}")
def rechercher_artiste(catalogue,critere,valeur):
    resultats = []
    for artiste in catalogue:
        if artiste.get("nom", "").lower() == valeur.lower() or artiste.get("genre", "").lower() == valeur.lower():
            resultats.append(artiste)
    return resultats
def ajouter_artiste(catalogue, artiste):
    for art in catalogue:
        if art.get("id") == artiste.get("id"):
            print("Id existant")
            return catalogue
    catalogue.append(artiste)
    print("Artiste ajouté avec succès !")
    with open("catalogue.json", "w", encoding="utf-8") as f:
        json.dump(catalogue, f, ensure_ascii=False, indent=2)
    return catalogue
def ajouter_album(catalogue, id_artiste, album):
    for artiste in catalogue:
        if artiste.get("id") == id_artiste:
            artiste["album"].append(album)
            break
    return catalogue