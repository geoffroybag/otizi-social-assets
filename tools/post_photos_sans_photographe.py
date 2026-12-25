#!/usr/bin/env python3
"""Carrousel « Conseil » : des photos sans photographe. Préparer, éclairer, cadrer, choisir, légender, retoucher sans tricher. Sans statistique ; repères techniques tirés du centre de ressources d'Airbnb (mise à jour le 8 nov. 2024, et 13 oct. 2025)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carrousel_lib import *

PROJ = work_dir("photos-sans-photographe", "project")
N = 9
NOSRC = "Conseils pratiques, sans statistique"
SRC_AIRBNB = "Source : Airbnb, centre de ressources, « Comment prendre de bonnes photos pour votre logement » (mise à jour le 8 nov. 2024)"
SRC_AIRBNB2 = "Sources : Airbnb, centre de ressources, « Comment prendre de bonnes photos pour votre logement » (8 nov. 2024) et « Comment ajouter les meilleures photos de votre logement » (13 oct. 2025)"
slides = {}

slides["Main.dc.html"] = page("Couverture", category_pill("Conseil", "conseil"),
    f"""
    {title_boxes([("Des photos", "white", 104), ("sans photographe", "mint", 76), ("qui donnent envie", "white", 78)])}
    <div>{para("Un téléphone, une matinée, un peu de méthode. Préparer, éclairer, cadrer, choisir : sept étapes pour refaire vous-même les photos de votre gîte ou de vos chambres, sans tricher sur ce que le voyageur trouvera.", 36, BODY, maxw=860)}
      <div style="width: 260px; height: 10px; border-radius: 5px; background: {ACCENT}; margin-top: 18px"></div></div>
    """,
    "Conseils pour les gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {INK}; font-weight: 900">Glisser {icon("arrow")}</span>',
    body_gap=44, cover=True)

slides["S1.dc.html"] = page("Avant de sortir le téléphone", f"2 / {N}",
    f"""
    {title_plain(["1. Préparez", "avant de photographier"], 72)}
    {para("Une photo ne rattrape pas une pièce en désordre. Le plus gros du travail se fait avant.", 32)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Ménage fait, lits tendus, coussins en place", "yes")}
      {item("Plans de travail et tables dégagés", "yes")}
      {item("Volets, stores et rideaux grands ouverts", "yes")}
      {item("Poubelles, câbles, produits ménagers, affaires personnelles", "no")}
    </div>
    {para("Et un geste qu'on oublie : essuyez l'objectif du téléphone.", 29, MUTED)}
    """,
    NOSRC, body_gap=26)

slides["S2.dc.html"] = page("La lumière", f"3 / {N}",
    f"""
    {title_plain(["2. Choisissez", "votre heure"])}
    {para("La lumière fait la photo. Elle est gratuite, mais elle a ses horaires.", 32)}
    <div style="display: flex; flex-direction: column; gap: 14px">
      {card("au moment où les pièces reçoivent le plus de soleil. S'il fait encore sombre, allumez toutes les lampes.", "L'intérieur :")}
      {card("à « l'heure dorée » : les soixante minutes qui suivent le lever du soleil, ou celles qui précèdent son coucher.", "L'extérieur :", light=True)}
      {card("il écrase les volumes et crée des reflets. À désactiver.", "Le flash :")}
    </div>
    """,
    SRC_AIRBNB, body_gap=28)

slides["S3.dc.html"] = page("Le cadrage", f"4 / {N}",
    f"""
    {title_plain(["3. Cadrez droit,", "à l'horizontale"])}
    {numbered([
        ("Tenez le téléphone à l'horizontale.", "Sur Airbnb, les photos sont recadrées en carré dans les résultats de recherche : une photo verticale y perd l'essentiel."),
        ("Restez à votre hauteur,", "sans pencher l'objectif vers le haut ou vers le bas. Les murs restent droits."),
        ("Activez la grille", "dans les réglages de l'appareil photo, et placez le sujet principal au centre."),
        ("Reculez dans un angle de la pièce", "plutôt que d'utiliser un objectif qui déforme."),
    ])}
    """,
    SRC_AIRBNB, body_gap=28)

slides["S4.dc.html"] = page("Quoi photographier", f"5 / {N}",
    f"""
    {title_plain(["4. Montrez tout,", "de près et de loin"])}
    {para("Chaque pièce et chaque espace accessible au voyageur, sous plusieurs angles. Ce qui n'est pas montré inquiète.", 31)}
    <div style="display: flex; flex-direction: column; gap: 14px">
      {card("la pièce entière, pour comprendre les volumes.", "Le plan large :")}
      {card("le coin repas, le lit, la douche : là où l'on se projette.", "Le plan moyen :")}
      {card("la cheminée, la machine à café, la vue depuis la fenêtre.", "Le détail :", light=True)}
    </div>
    {para("Pensez aussi à l'accès : marches, largeur des portes, plain-pied. Pour certains voyageurs, c'est la première question.", 29, MUTED)}
    """,
    SRC_AIRBNB, body_gap=24)

slides["S5.dc.html"] = page("Choisir et ordonner", f"6 / {N}",
    f"""
    {title_plain(["5. Triez,", "puis ordonnez"])}
    {para("Vous aurez cent photos. Le voyageur en regardera quelques-unes&nbsp;: les premières décident de la suite.", 31)}
    {numbered([
        ("La première photo", "est celle qui s'affiche dans les résultats : la plus forte, celle qui dit en une image pourquoi venir chez vous."),
        ("Ensuite, suivez la visite :", "pièces de vie, chambres, salles d'eau, extérieur, environs."),
        ("Une seule photo par angle.", "Deux images presque identiques n'apportent rien."),
    ])}
    {para("Airbnb demande au moins cinq photos pour publier une annonce.", 28, MUTED)}
    """,
    SRC_AIRBNB2, body_gap=24)

slides["S6.dc.html"] = page("Les légendes", f"7 / {N}",
    f"""
    {title_plain(["6. Écrivez", "les légendes"])}
    {para("Une légende ne décrit pas la photo : elle dit ce que la photo ne montre pas.", 32)}
    <div style="display: flex; flex-direction: column; gap: 14px">
      {card("« La salle à manger. »", "À éviter :")}
      {card("« La table s'allonge pour dix personnes. »", "À préférer :", light=True)}
      {card("« Chambre 2 : deux lits de 90 qui se rapprochent en un lit de 180. »", "Ou encore :", light=True)}
    </div>
    {para("L'exemple de la table vient d'Airbnb ; celui des lits est inventé.", 27, MUTED)}
    """,
    SRC_AIRBNB2, body_gap=28)

slides["S7.dc.html"] = page("Retoucher sans tricher", f"8 / {N}",
    f"""
    {title_plain(["7. Retouchez,", "sans tricher"])}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Redresser, recadrer", "yes")}
      {item("Ajuster la luminosité et le contraste", "yes")}
      {item("Effacer un pylône, agrandir une pièce, repeindre le ciel", "no")}
    </div>
    {para("Une photo trop flatteuse ne remplit pas la maison : elle prépare une déception à l'arrivée, puis un avis.", 31)}
    {card("au moins 1 200 × 800 pixels, et des fichiers de 10 Mo au plus. N'envoyez pas vos photos par une messagerie qui les compresse.", "Le repère d'Airbnb :", light=True)}
    """,
    SRC_AIRBNB, body_gap=28)

slides["S8.dc.html"] = page("À retenir", f"9 / {N}",
    f"""
    {title_plain(["À retenir"])}
    {numbered([
        ("Préparez :", "rangez, ouvrez les volets, essuyez l'objectif."),
        ("Éclairez :", "lumière du jour, sans flash ; l'extérieur au lever ou au coucher du soleil."),
        ("Cadrez :", "à l'horizontale, à votre hauteur, avec la grille."),
        ("Choisissez :", "la plus forte en premier, une légende utile sous chacune."),
        ("Refaites-les", "à chaque changement : literie, peinture, terrasse, saison."),
    ])}
    {para("Conseils sans statistique. Repères techniques : centre de ressources d'Airbnb, articles mis à jour le 8 nov. 2024 et publié le 13 oct. 2025.", 21, MUTED)}
    """,
    "Chaque semaine, des conseils pour les gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {VIOLET}; font-weight: 900">Suivez-nous {icon("arrow")}</span>',
    body_gap=24)

order = list(slides.keys())
titles = ["1 · Couverture", "2 · Préparer", "3 · La lumière", "4 · Le cadrage", "5 · Quoi photographier", "6 · Trier et ordonner", "7 · Les légendes", "8 · Retoucher", "9 · À retenir"]
write_all(slides, PROJ)
json.dump(canvas_json("Carrousel des photos sans photographe", order, titles), open(PROJ + "/canvas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
render_all(PROJ, order, work_dir("photos-sans-photographe", "png"))
print("ok", len(order))
