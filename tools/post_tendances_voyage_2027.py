#!/usr/bin/env python3
"""Carrousel « Vie d'hôte » : tendances de voyage 2027, ce que disent les études des plateformes (Booking.com, « Voyager autrement », 14 oct. 2026 ; Expedia Group, « Horizons 2027 », 14 oct. 2026) et ce qu'un hôte peut en faire. Intentions déclarées, pas des réservations."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carrousel_lib import *

PROJ = work_dir("tendances-voyage-2027", "project")
N = 9
SRC_BOOKING = "Source : Booking.com, « Voyager autrement : les neuf tendances qui marqueront 2027 », 14 oct. 2026 (1 004 voyageurs interrogés en France)"
SRC_EXPEDIA = "Source : Expedia Group, « Horizons 2027 » (Expedia, Hotels.com, Abritel), 14 oct. 2026, enquêtes OnePoll d'août 2026 (plusieurs pays)"
SRC_DEUX = "Sources : Booking.com, « Voyager autrement », 14 oct. 2026 · Expedia Group, « Horizons 2027 », 14 oct. 2026"
slides = {}

slides["Main.dc.html"] = page("Couverture", category_pill("Vie d'hôte", "vie"),
    f"""
    {title_boxes([("Voyager en 2027 :", "white", 84), ("ce que veulent", "mint", 92), ("vos futurs clients", "white", 80)])}
    <div>{para("Sortir de ses habitudes, partir pour un loisir, quitter le littoral, marcher pour se parler. Booking et Abritel ont publié leurs tendances pour 2027. Ce qu'elles disent, et ce qu'une maison d'hôtes peut en faire.", 36, BODY, maxw=860)}
      <div style="width: 260px; height: 10px; border-radius: 5px; background: {ACCENT}; margin-top: 18px"></div></div>
    """,
    "La vie des gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {INK}; font-weight: 900">Glisser {icon("arrow")}</span>',
    body_gap=44, cover=True)

slides["S1.dc.html"] = page("D'où viennent ces chiffres", f"2 / {N}",
    f"""
    {title_plain(["D'où viennent", "ces chiffres ?"])}
    {para("Chaque automne, les plateformes interrogent des voyageurs sur l'année suivante. Deux études ont paru le 14 octobre 2026.", 31)}
    <div style="display: flex; flex-direction: column; gap: 14px">
      {card("28 230 voyageurs dans 32 pays, dont 1 004 en France, interrogés en ligne en juillet et août 2026.", "Booking.com :")}
      {card("deux enquêtes OnePoll d'août 2026 : 26 000 adultes dans 16 pays, et 10 000 habitués des locations de vacances dans sept pays.", "Expedia, Hotels.com, Abritel :")}
      {card("ce sont des intentions déclarées, publiées par des entreprises qui vendent des voyages. Des signaux, pas des prévisions.", "À lire avec recul :", light=True)}
    </div>
    """,
    SRC_DEUX, body_gap=26)

slides["S2.dc.html"] = page("Sortir de ses habitudes", f"3 / {N}",
    f"""
    {title_plain(["1. Faire ce qui", "ne leur ressemble pas"], 72)}
    {stat("79&nbsp;%", "des voyageurs français aimeraient choisir des vacances pour vivre une expérience qui ne leur ressemble pas", 150)}
    {para("Le citadin veut traire une chèvre, le sportif veut ne rien faire. Booking appelle cela le « voyage en terre inconnue ».", 31)}
    {card("proposez une première fois. Une sortie champignons, un atelier pain, une nuit sans écran : ce que vos voisins savent faire et que vos voyageurs n'ont jamais essayé.", "Pour vous :", light=True)}
    """,
    SRC_BOOKING, body_gap=30)

slides["S3.dc.html"] = page("Partir pour un loisir", f"4 / {N}",
    f"""
    {title_plain(["2. Partir pour", "un loisir"])}
    {stat("68&nbsp;%", "des voyageurs interrogés se disent susceptibles de partir en 2027 pour un séjour centré sur un loisir", 150)}
    {para("Jeux de société entre amis, photographie, chasse aux antiquités, activités créatives : ce sont les loisirs les plus cités. Abritel parle de « hobbies partagés ».", 31)}
    {card("une grande table, une armoire de jeux, la liste des brocantes et des ateliers autour de chez vous. Et dites-le dans l'annonce.", "Pour vous :", light=True)}
    """,
    SRC_EXPEDIA, body_gap=30)

slides["S4.dc.html"] = page("Loin du littoral", f"5 / {N}",
    f"""
    {title_plain(["3. S'éloigner", "du littoral"])}
    {para("Près de 58 % des voyageurs interrogés ont séjourné loin de la côte dans les douze derniers mois. Ce qui les attire à l'intérieur des terres&nbsp;:", 30)}
    <div style="display: flex; flex-direction: column; gap: 18px">
      {bar("La culture, la gastronomie, la scène artistique locales", 32, 40)}
      {bar("Sortir des sentiers battus", 31, 40)}
      {bar("Éviter la foule", 29, 40)}
      {bar("Des prix plus doux que sur la côte", 27, 40)}
    </div>
    {para("Les petites villes de caractère plaisent à 65 % d'entre eux. Abritel parle du « charme de l'arrière-pays ».", 29, MUTED)}
    """,
    SRC_EXPEDIA, body_gap=28)

slides["S5.dc.html"] = page("Marcher pour se parler", f"6 / {N}",
    f"""
    {title_plain(["4. Marcher", "pour se parler"])}
    {stat("81&nbsp;%", "des voyageurs français disent qu'une activité de vacances les aide à avoir une conversation difficile", 150)}
    {para("La marche et la randonnée arrivent en tête, citées par 40 % d'entre eux. Et 32 % partiraient en vacances pour apaiser des tensions dans leur couple.", 31)}
    {card("trois boucles au départ de la maison, avec la durée, le dénivelé et l'endroit où s'arrêter. Dans le livret, et sur votre site.", "Pour vous :", light=True)}
    """,
    SRC_BOOKING, body_gap=30)

slides["S6.dc.html"] = page("Payer ce qu'on utilise", f"7 / {N}",
    f"""
    {title_plain(["5. Ne payer que", "ce qu'on utilise"])}
    {stat("61&nbsp;%", "des voyageurs français voudraient retirer de leur forfait les prestations qu'ils n'utiliseront pas", 150)}
    {para("L'argent pèse aussi sur le groupe : 40 % ont déjà connu des tensions en voyage parce que tout le monde n'avait pas le même budget.", 31)}
    {card("un prix de base clair, et des options à la carte : draps, ménage, petit-déjeuner, bois, panier d'arrivée. Chacun choisit, personne ne se sent piégé.", "Pour vous :", light=True)}
    """,
    SRC_BOOKING, body_gap=30)

slides["S7.dc.html"] = page("Ce que vous pouvez en faire", f"8 / {N}",
    f"""
    {title_plain(["Ce que vous", "pouvez en faire"])}
    {numbered([
        ("Nommez une expérience.", "Une seule, précise, datée si possible, plutôt qu'une liste d'activités « à proximité »."),
        ("Équipez un loisir.", "Jeux, livres, matériel de dessin, établi à vélos : ce qui correspond à votre maison."),
        ("Vendez l'intérieur des terres.", "Le calme, le marché, la table du village, le prix. C'est ce que ces voyageurs disent chercher."),
        ("Détaillez vos options.", "Un prix de base, et ce qui s'ajoute, visible avant de réserver."),
    ])}
    """,
    SRC_DEUX, body_gap=28)

slides["S8.dc.html"] = page("À retenir", f"9 / {N}",
    f"""
    {title_plain(["À retenir"])}
    {numbered([
        ("79 % des voyageurs français", "veulent une expérience qui ne leur ressemble pas (Booking.com)."),
        ("68 % des voyageurs interrogés", "pourraient partir pour un loisir en 2027 (Abritel)."),
        ("L'arrière-pays attire :", "culture locale, chemins de traverse, moins de foule, prix plus doux."),
        ("Ce sont des intentions,", "pas des réservations : des idées à tester, pas un plan à suivre."),
    ])}
    {para("Sources : Booking.com, « Voyager autrement : Booking.com dévoile les neuf tendances qui marqueront 2027 », 14 oct. 2026 (28 230 voyageurs, 32 pays, dont 1 004 en France) · Expedia Group, « Horizons 2027 : les tendances de voyage », 14 oct. 2026 (enquêtes OnePoll d'août 2026 : 26 000 adultes dans 16 pays et 10 000 dans sept pays ; chiffres non détaillés par pays).", 21, MUTED)}
    """,
    "Chaque semaine, la vie des gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {VIOLET}; font-weight: 900">Suivez-nous {icon("arrow")}</span>',
    body_gap=26)

order = list(slides.keys())
titles = ["1 · Couverture", "2 · D'où viennent ces chiffres", "3 · Sortir de ses habitudes", "4 · Partir pour un loisir", "5 · Loin du littoral", "6 · Marcher pour se parler", "7 · Payer ce qu'on utilise", "8 · Ce que vous pouvez en faire", "9 · À retenir"]
write_all(slides, PROJ)
json.dump(canvas_json("Carrousel tendances de voyage 2027", order, titles), open(PROJ + "/canvas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
render_all(PROJ, order, work_dir("tendances-voyage-2027", "png"))
print("ok", len(order))
