#!/usr/bin/env python3
"""Carrousel « Conseil » : l'arrivée autonome sans stress. Choisir le dispositif, le poser au bon endroit, écrire le message d'arrivée, gérer les codes, prévoir la panne, rester présent à distance. Sans statistique. Repères : Airbnb, centre d'aide (article n° 1207, lu le 1er janv. 2027) et centre de ressources (« Proposer l'arrivée autonome pour plus de sérénité », 31 août 2026) ; paris.fr (arrêté du 24 janv. 2025, page mise à jour le 22 avr. 2026) ; Nice (24matins, 20 oct. 2023) ; service-public F17452 (chambres d'hôtes, vérifiée le 1er janv. 2027). Toulouse (403) non cité ; montants d'amende non cités (absents des pages officielles lues)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carrousel_lib import *

SLUG = "arrivee-autonome"
PROJ = work_dir(SLUG, "project")
N = 9
NOSRC = "Conseils pratiques, sans statistique"
SRC_1207 = "Source : Airbnb, centre d'aide, « Arrivée autonome » (article n° 1207, lu le 1er janv. 2027)"
SRC_CH = "Source : service-public.gouv.fr, fiche « Ouvrir une chambre d'hôtes » (F17452, vérifiée le 1er janv. 2027)"
SRC_VILLES = "Sources : Ville de Paris, « Boîtes à clés interdites sur l'espace public » (mise à jour le 22 avr. 2026) · 24matins (20 oct. 2023), pour Nice"
SRC_RES = "Source : Airbnb, centre de ressources, « Proposer l'arrivée autonome pour plus de sérénité » (31 août 2026)"
slides = {}

slides["Main.dc.html"] = page("Couverture", category_pill("Conseil", "conseil"),
    f"""
    {title_boxes([("L'arrivée", "white", 104), ("autonome", "mint", 104), ("sans stress", "white", 96)])}
    <div>{para("Un train en retard, une arrivée à 23 heures, et personne n'attend sur le pas de la porte. Le bon dispositif, le bon endroit, le bon message : six réglages pour que vos voyageurs entrent seuls, et que vous dormiez.", 36, BODY, maxw=860)}
      <div style="width: 260px; height: 10px; border-radius: 5px; background: {ACCENT}; margin-top: 18px"></div></div>
    """,
    "Conseils pour les gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {INK}; font-weight: 900">Glisser {icon("arrow")}</span>',
    body_gap=44, cover=True)

slides["S1.dc.html"] = page("Le dispositif", f"2 / {N}",
    f"""
    {title_plain(["1. Choisissez", "votre dispositif"])}
    {para("L'arrivée autonome, selon Airbnb, c'est permettre au voyageur d'entrer « en l'absence de l'hôte ». Trois moyens pour un gîte :", 31)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {card("simple et sans pile. Mais une clé peut se perdre, ou repartir dans une valise.", "La boîte à clés sécurisée :")}
      {card("pas de clé du tout. Le code se compose sur la porte.", "La serrure à digicode :", light=True)}
      {card("code ou téléphone, réglable à distance. Elle dépend de ses piles, parfois du réseau.", "La serrure connectée :")}
    </div>
    """,
    SRC_1207, body_gap=26)

slides["S2.dc.html"] = page("Chambres d'hôtes", f"3 / {N}",
    f"""
    {title_plain(["Chambres d'hôtes :", "ce n'est pas pour vous"], 70)}
    {para("La chambre d'hôtes se définit par l'accueil chez l'habitant. La fiche officielle est nette :", 31)}
    {card("« L'accueil des clients doit s'effectuer en personne par le loueur. La seule mise à disposition des clés via une boîte à clés n'est pas possible. »", "service-public.gouv.fr :", light=True)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Un gîte, un meublé de tourisme : l'arrivée autonome est possible", "yes")}
      {item("Une chambre d'hôtes : l'accueil se fait en personne", "no")}
    </div>
    """,
    SRC_CH, body_gap=28)

slides["S3.dc.html"] = page("Le bon endroit", f"4 / {N}",
    f"""
    {title_plain(["2. Posez-la", "au bon endroit"])}
    {para("Une boîte à clés se fixe chez vous, pas dans la rue. À Paris, un arrêté du 24 janvier 2025 les interdit sur le mobilier urbain.", 31)}
    {stat("15&nbsp;jours", "pour retirer une boîte signalée par un autocollant à Paris ; passé ce délai, elle est enlevée et détruite", 120)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Sur votre mur, votre portail, dans votre cour", "yes")}
      {item("Sur un potelet, une barrière, un arceau à vélos", "no")}
    </div>
    {para("Nice a pris un arrêté comparable. En copropriété, la grille ou la façade relèvent du syndic : demandez avant de percer.", 28, MUTED)}
    """,
    SRC_VILLES, body_gap=22)

slides["S4.dc.html"] = page("Le message", f"5 / {N}",
    f"""
    {title_plain(["3. Écrivez le", "message d'arrivée"])}
    {para("Le voyageur le lira dans sa voiture, de nuit, fatigué par la route. Écrivez-le pour ce moment-là.", 31)}
    {numbered([
        ("L'adresse exacte", "et où se garer."),
        ("Le chemin jusqu'à la porte,", "étape par étape, avec une photo de l'entrée et une de la boîte ou de la serrure."),
        ("Le code,", "et le geste pour ouvrir."),
        ("Un numéro", "qui répond."),
    ])}
    {para("Sur Airbnb, les instructions partent automatiquement 24 à 48 heures avant l'arrivée. En direct, envoyez-les vous-même dans le même délai.", 28, MUTED)}
    """,
    SRC_RES, body_gap=22)

slides["S5.dc.html"] = page("Les codes", f"6 / {N}",
    f"""
    {title_plain(["4. Un code", "par séjour"])}
    {card("« Il est important de fournir un code d'accès unique à chaque voyageur. »", "Le conseil d'Airbnb :", light=True)}
    {para("Un code qui ne change jamais finit par être connu de tous ceux qui sont passés chez vous.", 31)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Changez le code de la boîte à chaque départ, pendant le ménage", "yes")}
      {item("Serrure à code : un code par réservation, actif pour les dates du séjour si elle le permet", "yes")}
      {item("Le code dans l'annonce, ou envoyé des semaines à l'avance", "no")}
    </div>
    """,
    SRC_RES, body_gap=26)

slides["S6.dc.html"] = page("Le plan B", f"7 / {N}",
    f"""
    {title_plain(["5. Prévoyez", "la panne"])}
    {para("La pile à plat, le code mal noté, la clé repartie avec le client précédent : cela arrivera un samedi soir. Le plan B se prépare avant.", 31)}
    {numbered([
        ("Un double des clés", "chez un voisin, ou chez la personne qui fait le ménage."),
        ("Des piles de rechange,", "remplacées à date fixe, sans attendre l'alerte."),
        ("Une serrure qui s'ouvre aussi à la clé,", "pour le jour où l'électronique ne répond plus."),
        ("Un téléphone allumé", "les soirs d'arrivée, et une deuxième personne à appeler."),
    ])}
    """,
    NOSRC, body_gap=26)

slides["S7.dc.html"] = page("Rester présent", f"8 / {N}",
    f"""
    {title_plain(["6. Autonome ne veut", "pas dire absent"], 72)}
    {para("Personne sur le pas de la porte, mais quelqu'un derrière le séjour. C'est ce que le voyageur doit sentir.", 32)}
    <div style="display: flex; flex-direction: column; gap: 14px">
      {card("le chauffage allumé, une lampe, un mot sur la table.", "À l'arrivée :")}
      {card("un message court : « Bien installés ? Tout fonctionne ? »", "Le soir même ou le lendemain :", light=True)}
      {card("le livret d'accueil répond au reste : wifi, poubelles, chauffage.", "Pendant le séjour :")}
    </div>
    """,
    NOSRC, body_gap=28)

slides["S8.dc.html"] = page("À retenir", f"9 / {N}",
    f"""
    {title_plain(["À retenir"])}
    {numbered([
        ("Gîte : oui.", "Chambre d'hôtes : l'accueil se fait en personne."),
        ("La boîte à clés", "se fixe chez vous, pas sur la voie publique."),
        ("Le message d'arrivée :", "étapes, photos, code, numéro, un à deux jours avant."),
        ("Un code par séjour,", "un double des clés et des piles d'avance."),
        ("Un message", "le lendemain : autonome, pas absent."),
    ])}
    {para("Conseils sans statistique. Repères : Airbnb, centre d'aide (article n° 1207) et centre de ressources (31 août 2026) · Ville de Paris (page mise à jour le 22 avr. 2026) · 24matins (20 oct. 2023) · service-public.gouv.fr, fiche F17452 (vérifiée le 1er janv. 2027).", 21, MUTED)}
    """,
    "Chaque semaine, des conseils pour les gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {VIOLET}; font-weight: 900">Suivez-nous {icon("arrow")}</span>',
    body_gap=24)

order = list(slides.keys())
titles = ["1 · Couverture", "2 · Le dispositif", "3 · Chambres d'hôtes", "4 · Le bon endroit", "5 · Le message", "6 · Les codes", "7 · Le plan B", "8 · Rester présent", "9 · À retenir"]
write_all(slides, PROJ)
json.dump(canvas_json("Carrousel arrivée autonome", order, titles), open(PROJ + "/canvas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
render_all(PROJ, order, work_dir(SLUG, "png"))
print("ok", len(order))
