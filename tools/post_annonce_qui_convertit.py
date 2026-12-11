#!/usr/bin/env python3
"""Carrousel « Conseil » : rédiger une annonce qui donne envie de réserver (titre, premières lignes, faits concrets, questions pratiques, défauts annoncés, structure, relecture). Sans statistique."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carrousel_lib import *

PROJ = work_dir("annonce-qui-convertit", "project")
N = 9
NOSRC = "Conseil · gîtes et chambres d'hôtes"
slides = {}

slides["Main.dc.html"] = page("Couverture", category_pill("Conseil", "conseil"),
    f"""
    {title_boxes([("L'annonce", "white", 110), ("qui donne envie", "mint", 86), ("de réserver", "white", 96)])}
    <div>{para("Un voyageur compare plusieurs maisons sur son téléphone. La vôtre a un titre, une photo et deux lignes pour le retenir. Sept règles d'écriture, sans jargon ni superlatifs, à appliquer sur vos annonces comme sur votre site.", 36, BODY, maxw=860)}
      <div style="width: 260px; height: 10px; border-radius: 5px; background: {ACCENT}; margin-top: 18px"></div></div>
    """,
    "Conseils pour les gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {INK}; font-weight: 900">Glisser {icon("arrow")}</span>',
    body_gap=44, cover=True)

slides["S1.dc.html"] = page("On ne lit pas, on balaie", f"2 / {N}",
    f"""
    {title_plain(["On ne lit pas", "une annonce, on la balaie"], 70)}
    {para("Dans une liste de résultats, le voyageur voit une photo, un titre et un prix. S'il ouvre l'annonce, il lit le début du texte. Le reste est replié derrière un bouton « Afficher plus ».", 32)}
    {card("ce qui compte le plus doit être écrit en premier. Une annonce se construit comme un article de journal, l'essentiel en haut et les détails ensuite.", "La conséquence :", light=True)}
    {para("Les règles qui suivent valent pour une plateforme comme pour la page de votre propre site.", 30, MUTED)}
    """,
    NOSRC, body_gap=32)

slides["S2.dc.html"] = page("Le titre", f"3 / {N}",
    f"""
    {title_plain(["1 · Un titre", "qui décrit"])}
    {para("Un bon titre dit ce que c'est, pour combien de personnes, et le détail que les autres n'ont pas. Il ne dit pas que c'est charmant.", 31)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("« Gîte de charme au calme, idéal famille »", "no")}
      {item("« Maison en pierre pour 6, poêle à bois, rivière au bout du jardin »", "yes")}
      {item("« Superbe chambre d'hôtes cosy !!! »", "no")}
      {item("« Chambre avec terrasse, vue sur les vignes, à 10 min de Beaune »", "yes")}
    </div>
    {para("Le nom de votre maison parle à vos habitués, pas à celui qui vous découvre : gardez-le pour la fin du titre.", 28, MUTED)}
    """,
    NOSRC, body_gap=28)

slides["S3.dc.html"] = page("Les deux premières lignes", f"4 / {N}",
    f"""
    {title_plain(["2 · Les deux", "premières lignes"])}
    {para("Elles répondent à trois questions, dans cet ordre : pour qui, où, et qu'est-ce qu'on y fait qu'on ne fait pas ailleurs.", 31)}
    {card("« Une ancienne bergerie pour deux familles ou une bande d'amis, à vingt minutes d'Annecy. Dix couchages, une grande table dehors, et le départ des sentiers au portail. »", "Par exemple :", light=True)}
    {para("L'histoire de la maison, la rénovation, votre parcours : plus bas. Le voyageur veut d'abord savoir si c'est pour lui.", 30)}
    """,
    NOSRC, body_gap=32)

slides["S4.dc.html"] = page("Des faits, pas des adjectifs", f"5 / {N}",
    f"""
    {title_plain(["3 · Des faits,", "pas des adjectifs"])}
    {para("« Charmant », « cosy », « idéalement situé » : tout le monde l'écrit, personne ne le croit. Un fait se vérifie et se retient.", 31)}
    <div style="display: flex; flex-direction: column; gap: 14px">
      {card("« La boulangerie est à huit minutes à pied, le lac à un quart d'heure en voiture. »", "Au lieu de « bien situé » :")}
      {card("« Deux lits de 160, un lit superposé, des volets dans chaque chambre. »", "Au lieu de « couchages confortables » :")}
      {card("« Le premier voisin est à 300 mètres. On entend la rivière, pas la route. »", "Au lieu de « au calme » :")}
    </div>
    """,
    NOSRC, body_gap=28)

slides["S5.dc.html"] = page("Les questions pratiques", f"6 / {N}",
    f"""
    {title_plain(["4 · Répondez avant", "qu'on vous demande"], 72)}
    {para("Chaque question laissée sans réponse est une raison d'aller voir l'annonce suivante. Les mêmes reviennent toujours :", 31)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Les draps et les serviettes sont-ils fournis ? Le ménage est-il compris ?", "yes")}
      {item("Où se gare-t-on, et combien de voitures ?", "yes")}
      {item("Le wifi suffit-il pour travailler ? Y a-t-il du réseau mobile ?", "yes")}
      {item("Y a-t-il des escaliers ? Les animaux sont-ils acceptés ?", "yes")}
      {item("À quelle heure peut-on arriver, et comment ?", "yes")}
    </div>
    """,
    NOSRC, body_gap=28)

slides["S6.dc.html"] = page("Dites ce qui ne va pas", f"7 / {N}",
    f"""
    {title_plain(["5 · Dites aussi", "ce qui ne va pas"])}
    {para("Un défaut écrit dans l'annonce écarte le voyageur à qui la maison ne convient pas. Un défaut découvert sur place devient un avis.", 31)}
    {numbered([
        ("L'escalier est raide,", "et la chambre du haut ne convient pas aux tout-petits."),
        ("Il n'y a pas de climatisation :", "des murs épais, des volets et un ventilateur par chambre."),
        ("La route passe devant la maison,", "les chambres donnent sur le jardin."),
        ("Le premier commerce est à douze kilomètres :", "on fait les courses en arrivant."),
    ])}
    """,
    NOSRC, body_gap=28)

slides["S7.dc.html"] = page("Structure et relecture", f"8 / {N}",
    f"""
    {title_plain(["6 et 7 · Aérez,", "puis relisez"])}
    {numbered([
        ("Un bloc par sujet,", "quelques lignes chacun : la maison, les couchages, dehors, aux alentours, le pratique."),
        ("Des phrases courtes,", "sans majuscules ni points d'exclamation en série. Les listes sont faites pour les équipements, pas pour l'ambiance."),
        ("Relisez sur votre téléphone,", "à voix haute. Ce qui accroche à l'oral accroche à l'écran."),
        ("Mettez à jour à chaque saison :", "le poêle en novembre, la terrasse en mai. Et corrigez ce que les questions de vos voyageurs vous ont appris."),
    ])}
    """,
    NOSRC, body_gap=28)

slides["S8.dc.html"] = page("La check-list", f"9 / {N}",
    f"""
    {title_plain(["La check-list", "de l'annonce"])}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Le titre dit ce que c'est, pour combien, et le détail qui vous distingue", "yes")}
      {item("Les deux premières lignes disent pour qui, où, et quoi d'unique", "yes")}
      {item("Chaque adjectif est remplacé par un fait", "yes")}
      {item("Draps, ménage, parking, wifi, escaliers, animaux, arrivée : tout y est", "yes")}
      {item("Les défauts sont écrits, sans s'excuser", "yes")}
      {item("Des blocs courts, relus sur téléphone, à jour pour la saison", "yes")}
    </div>
    {para("Conseils de rédaction, sans statistique. Les exemples sont fictifs.", 22, MUTED)}
    """,
    "Chaque semaine, des conseils pour les gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {VIOLET}; font-weight: 900">Suivez-nous {icon("arrow")}</span>',
    body_gap=26)

order = list(slides.keys())
titles = ["1 · Couverture", "2 · On balaie", "3 · Le titre", "4 · Les deux premières lignes", "5 · Des faits", "6 · Les questions pratiques", "7 · Ce qui ne va pas", "8 · Aérez, relisez", "9 · Check-list"]
write_all(slides, PROJ)
json.dump(canvas_json("Carrousel annonce qui convertit", order, titles), open(PROJ + "/canvas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
render_all(PROJ, order, work_dir("annonce-qui-convertit", "png"))
print("ok", len(order))
