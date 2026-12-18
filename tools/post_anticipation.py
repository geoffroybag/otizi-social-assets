#!/usr/bin/env python3
"""Carrousel « Conseil » : anticiper les questions, les besoins et les objections du voyageur, de la réservation au départ (carnet de questions, message de confirmation, message d'avant-arrivée, première soirée, imprévus, retour). Idée de Geoffroy (4 nov. 2026). Sans statistique."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carrousel_lib import *

PROJ = work_dir("anticipation", "project")
N = 8
NOSRC = "Conseil · gîtes et chambres d'hôtes"
slides = {}

slides["Main.dc.html"] = page("Couverture", category_pill("Conseil", "conseil"),
    f"""
    {title_boxes([("Répondre avant", "white", 100), ("qu'on vous pose", "mint", 88), ("la question", "white", 100)])}
    <div>{para("Les hôtes dont on se souvient ne répondent pas plus vite que les autres : ils répondent avant. Une méthode en cinq temps pour devancer les questions de vos voyageurs, de la réservation au départ.", 36, BODY, maxw=860)}
      <div style="width: 260px; height: 10px; border-radius: 5px; background: {ACCENT}; margin-top: 18px"></div></div>
    """,
    "Conseils pour les gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {INK}; font-weight: 900">Glisser {icon("arrow")}</span>',
    body_gap=44, cover=True)

slides["S1.dc.html"] = page("Une question, un manque", f"2 / {N}",
    f"""
    {title_plain(["Une question posée,", "c'est une info qui manquait"], 66)}
    {para("Quand un voyageur vous écrit pour savoir où se garer, ce n'est pas lui qui est distrait. L'information n'était pas là où il l'a cherchée, au moment où il en avait besoin.", 32)}
    {card("pour chaque question reçue, demandez-vous où et quand la réponse aurait dû se trouver. Puis mettez-la à cet endroit.", "Le principe :", light=True)}
    {para("Vous y gagnez du temps, et le voyageur de la tranquillité : il a le sentiment d'être attendu.", 30, MUTED)}
    """,
    NOSRC, body_gap=32)

slides["S2.dc.html"] = page("Le carnet de questions", f"3 / {N}",
    f"""
    {title_plain(["1 · Tenez un carnet", "de questions"], 74)}
    {para("Votre meilleure source, ce sont vos messages. Pendant une saison, notez chaque question, avec le moment où elle arrive.", 31)}
    {numbered([
        ("Avant de réserver :", "le prix, l'annulation, les couchages, les animaux. La réponse va sur votre site et vos annonces."),
        ("Avant d'arriver :", "l'itinéraire, l'heure, les clés, ce qu'il faut apporter. La réponse va dans un message."),
        ("Sur place :", "le chauffage, le wifi, les poubelles, le four. La réponse va dans le livret d'accueil."),
    ])}
    {para("Une question posée deux fois mérite d'être traitée une fois pour toutes.", 28, MUTED)}
    """,
    NOSRC, body_gap=26)

slides["S3.dc.html"] = page("Après la réservation", f"4 / {N}",
    f"""
    {title_plain(["2 · Juste après", "la réservation"], 74)}
    {para("Le voyageur vient de payer. C'est le moment où il se demande s'il a bien fait. Le silence nourrit ce doute.", 31)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Une confirmation immédiate, avec les dates et le montant payé", "yes")}
      {item("Ce qui reste à régler, et quand", "yes")}
      {item("Ce qui va se passer ensuite : « Nous vous écrirons une semaine avant votre arrivée »", "yes")}
      {item("Un nom et un numéro à appeler en cas de besoin", "yes")}
    </div>
    """,
    NOSRC, body_gap=28)

slides["S4.dc.html"] = page("Avant l'arrivée", f"5 / {N}",
    f"""
    {title_plain(["3 · Une semaine", "avant l'arrivée"], 74)}
    {para("Un seul message, envoyé au bon moment, répond à presque tout ce qu'on vous aurait demandé la veille au soir.", 31)}
    {numbered([
        ("Le trajet :", "l'adresse exacte, le dernier kilomètre que le GPS connaît mal, où se garer."),
        ("L'arrivée :", "à partir de quelle heure, comment entrer, que faire en cas de retard."),
        ("Les valises :", "ce qui est fourni, ce qu'il faut apporter."),
        ("Les courses :", "le dernier commerce sur la route et ses horaires."),
    ])}
    """,
    NOSRC, body_gap=28)

slides["S5.dc.html"] = page("La première soirée", f"6 / {N}",
    f"""
    {title_plain(["4 · Pensez à", "la première soirée"], 74)}
    {para("On arrive fatigué, souvent tard, parfois de nuit. Les besoins de cette première heure sont toujours les mêmes.", 31)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("De la lumière dehors et un chemin jusqu'à la porte", "yes")}
      {item("Une maison chauffée, ou fraîche, avant l'arrivée", "yes")}
      {item("Le code du wifi visible, sans chercher", "yes")}
      {item("De quoi tenir jusqu'au lendemain : café, thé, sel, huile", "yes")}
      {item("Une adresse pour dîner, ouverte ce soir-là", "yes")}
    </div>
    """,
    NOSRC, body_gap=28)

slides["S6.dc.html"] = page("Les imprévus", f"7 / {N}",
    f"""
    {title_plain(["5 · Prévoyez", "ce qui se passe mal"], 74)}
    {para("Anticiper, c'est aussi répondre aux contrariétés avant qu'elles deviennent des reproches.", 31)}
    <div style="display: flex; flex-direction: column; gap: 14px">
      {card("une page d'idées pour un jour de pluie, avec des adresses vérifiées cette année.", "Il pleut :")}
      {card("où est le disjoncteur, comment relancer la box, qui appeler. Une page du livret, pas un appel à 22 heures.", "Une panne :")}
      {card("un message au deuxième jour : « Tout va bien ? Il vous manque quelque chose ? » Un souci dit sur place se règle. Un souci tu finit dans un avis.", "Un doute :", light=True)}
    </div>
    """,
    NOSRC, body_gap=30)

slides["S7.dc.html"] = page("À retenir", f"8 / {N}",
    f"""
    {title_plain(["La méthode", "en cinq temps"])}
    {numbered([
        ("Notez", "chaque question reçue et le moment où elle arrive."),
        ("Confirmez", "tout de suite, et annoncez la suite."),
        ("Écrivez", "une semaine avant l'arrivée : trajet, clés, valises, courses."),
        ("Préparez", "la première soirée comme si vous arriviez de nuit."),
        ("Prévoyez", "la pluie, la panne, et prenez des nouvelles au deuxième jour."),
    ])}
    {para("Conseils tirés de la pratique, sans statistique. Les exemples sont fictifs.", 22, MUTED)}
    """,
    "Chaque semaine, des conseils pour les gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {VIOLET}; font-weight: 900">Suivez-nous {icon("arrow")}</span>',
    body_gap=24)

order = list(slides.keys())
titles = ["1 · Couverture", "2 · Une info qui manquait", "3 · Le carnet de questions", "4 · Après la réservation", "5 · Avant l'arrivée", "6 · La première soirée", "7 · Les imprévus", "8 · La méthode"]
write_all(slides, PROJ)
json.dump(canvas_json("Carrousel anticipation", order, titles), open(PROJ + "/canvas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
render_all(PROJ, order, work_dir("anticipation", "png"))
print("ok", len(order))
