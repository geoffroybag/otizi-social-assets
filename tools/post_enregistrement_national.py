#!/usr/bin/env python3
"""Carrousel « Actu » : enregistrement national des meublés de tourisme (loi du 19 novembre 2024), téléservice annoncé par la DGE pour le premier trimestre 2027 ; qui devra s'enregistrer, la démarche prévue, que faire d'ici là (version « ce qui est prévu », état au 11 décembre 2026)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carrousel_lib import *

PROJ = work_dir("enregistrement-national", "project")
N = 9
SRC_LOI = "Sources : loi n° 2024-1039 du 19 nov. 2024 · Code du tourisme, art. L. 324-1-1 · décret n° 2026-196 du 19 mars 2026"
SRC_DGE = "Source : Direction générale des entreprises (DGE), page « L'API meublés » et sa foire aux questions, mise à jour le 26 nov. 2026"
SRC_DGE_SP = "Sources : DGE, foire aux questions (26 nov. 2026) · service-public.gouv.fr, fiche F2043 (vérifiée le 21 mai 2026)"
SRC_SANC = "Sources : Code du tourisme, art. L. 324-1-1, V, cité par la DGE (26 nov. 2026)"
slides = {}

slides["Main.dc.html"] = page("Couverture", category_pill("Actu", "actu"),
    f"""
    {title_boxes([("Meublés de tourisme :", "white", 62), ("le numéro national", "mint", 78), ("attendra 2027", "white", 84)])}
    <div>{para("La loi prévoyait un téléservice national d'enregistrement au plus tard le 20 mai 2026. L'administration l'annonce maintenant pour le premier trimestre 2027. Qui devra s'enregistrer, avec quelles pièces, et que faire d'ici là.", 35, BODY, maxw=880)}
      <div style="width: 260px; height: 10px; border-radius: 5px; background: {ACCENT}; margin-top: 18px"></div></div>
    """,
    "L'actu des gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {INK}; font-weight: 900">Glisser {icon("arrow")}</span>',
    body_gap=44, cover=True)

slides["S1.dc.html"] = page("Ce que prévoit la loi", f"2 / {N}",
    f"""
    {title_plain(["Ce que prévoit", "la loi"])}
    {para("La loi du 19 novembre 2024, dite loi Le Meur, généralise l'enregistrement des meublés de tourisme : une déclaration en ligne, sur un téléservice national unique, qui délivre un numéro à afficher sur chaque annonce.", 31)}
    <div style="display: flex; flex-direction: column; gap: 14px">
      {card("seules les communes qui l'ont décidé exigent un numéro d'enregistrement. Ailleurs, une simple déclaration en mairie suffit.", "Aujourd'hui :")}
      {card("un numéro pour chaque meublé, dans toutes les communes. Le décret du 19 mars 2026 confie le téléservice à la Direction générale des entreprises (DGE).", "Demain :", light=True)}
    </div>
    """,
    SRC_LOI, body_gap=30)

slides["S2.dc.html"] = page("Où on en est", f"3 / {N}",
    f"""
    {title_plain(["Où on en est"])}
    {para("La loi fixait une date butoir : le 20 mai 2026. Elle est passée sans ouverture du téléservice.", 31)}
    {stat("T1&nbsp;2027", "la mise en service est « prévue pour le premier trimestre de l'année 2027 », écrit la DGE", 104)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Aucune date précise, aucun nom et aucune adresse ne sont encore publiés", "no")}
      {item("La démarche se fera depuis une page du site de la DGE : passez par les sites en .gouv.fr", "yes")}
    </div>
    """,
    SRC_DGE, body_gap=30)

slides["S3.dc.html"] = page("Qui devra s'enregistrer", f"4 / {N}",
    f"""
    {title_plain(["Qui devra", "s'enregistrer"])}
    {para("À l'ouverture, « tous les loueurs, sans exception », selon la DGE.", 31)}
    <div style="display: flex; flex-direction: column; gap: 12px">
      {item("Chaque meublé de tourisme : un numéro par logement", "yes")}
      {item("Votre résidence principale, si vous la louez quelques semaines par an", "yes")}
      {item("Les communes où rien n'est demandé aujourd'hui", "yes")}
      {item("Pas les chambres d'hôtes : elles gardent leur déclaration en mairie", "no")}
    </div>
    {para("La DGE écarte aussi du téléservice les péniches et bateaux, cabanes, yourtes, bulles et roulottes.", 28, MUTED)}
    """,
    SRC_DGE, body_gap=28)

slides["S4.dc.html"] = page("La démarche prévue", f"5 / {N}",
    f"""
    {title_plain(["La démarche", "prévue"])}
    {numbered([
        ("Un formulaire en ligne,", "sur la plateforme publique Démarche Numérique, accessible depuis une page du site de la DGE."),
        ("Les pièces annoncées :", "une pièce d'identité et, si le meublé est votre résidence principale, votre avis d'imposition. La liste est « en cours de stabilisation »."),
        ("Le changement d'usage,", "si votre commune l'exige : la référence et la date de l'autorisation seront demandées."),
        ("Un numéro délivré automatiquement,", "sans validation de la commune : le trigramme FRA, le code Insee de la commune, puis une partie aléatoire."),
    ])}
    """,
    SRC_DGE, body_gap=28)

slides["S5.dc.html"] = page("Vous avez déjà un numéro", f"6 / {N}",
    f"""
    {title_plain(["Vous avez déjà", "un numéro ?"])}
    {para("Les numéros délivrés par les communes (13 caractères : code Insee, identifiant, clé de contrôle) ne seront pas repris tels quels.", 31)}
    <div style="display: flex; flex-direction: column; gap: 14px">
      {card("vous aurez « plusieurs mois » pour le renouveler sur le téléservice national.", "À l'ouverture :", light=True)}
      {card("l'ancien numéro deviendra invalide. La durée exacte de la période de transition n'est pas publiée.", "Ensuite :")}
      {card("votre numéro actuel reste valable, et reste obligatoire sur vos annonces.", "D'ici là :")}
    </div>
    """,
    SRC_DGE_SP, body_gap=30)

slides["S6.dc.html"] = page("D'ici là", f"7 / {N}",
    f"""
    {title_plain(["D'ici là :", "les règles de votre commune"], 66)}
    {para("Jusqu'à l'ouverture, écrit la DGE, vos obligations restent celles « actuellement applicables dans votre commune ».", 31)}
    {numbered([
        ("Votre commune a son propre enregistrement :", "continuez de l'utiliser, et affichez le numéro sur chaque annonce."),
        ("Sinon :", "la déclaration en mairie reste due quand elle est requise, par le formulaire Cerfa 14004 ou le téléservice de la commune."),
        ("Les plateformes", "ne peuvent pas exiger de numéro dans une commune sans procédure d'enregistrement avant l'ouverture du téléservice."),
    ])}
    """,
    SRC_DGE_SP, body_gap=28)

slides["S7.dc.html"] = page("Les sanctions", f"8 / {N}",
    f"""
    {title_plain(["Les sanctions", "prévues"])}
    {para("La loi a relevé les plafonds des amendes administratives, prononcées par la commune.", 31)}
    {stat("10&nbsp;000&nbsp;€", "au plus pour un meublé loué sans déclaration", 100)}
    {stat("20&nbsp;000&nbsp;€", "au plus pour une fausse déclaration ou un faux numéro", 100)}
    {para("Dans les communes qui ont déjà l'enregistrement, les plateformes doivent retirer toute annonce sans numéro.", 29, MUTED)}
    """,
    SRC_SANC, body_gap=32)

slides["S8.dc.html"] = page("À retenir", f"9 / {N}",
    f"""
    {title_plain(["À retenir"])}
    {numbered([
        ("Le calendrier :", "le téléservice national n'est pas ouvert. La DGE l'annonce pour le premier trimestre 2027, sans date précise."),
        ("Qui :", "tous les loueurs de meublés de tourisme, pour chaque logement, résidence principale comprise. Pas les chambres d'hôtes."),
        ("En attendant :", "les règles de votre commune s'appliquent. Gardez sous la main pièce d'identité, avis d'imposition et numéro actuel."),
    ])}
    {para("Sources : loi n° 2024-1039 du 19 nov. 2024 · Code du tourisme, art. L. 324-1-1 · décret n° 2026-196 du 19 mars 2026 · Direction générale des entreprises, « L'API meublés » et foire aux questions (mise à jour le 26 nov. 2026) · service-public.gouv.fr, fiche F2043 (vérifiée le 21 mai 2026). État au 11 décembre 2026 : pièces, format du numéro et durée de la transition peuvent encore changer.", 21, MUTED)}
    """,
    "Chaque semaine, ce qui change pour les gîtes et chambres d'hôtes",
    f'<span style="display: inline-flex; align-items: center; gap: 10px; color: {VIOLET}; font-weight: 900">Suivez-nous {icon("arrow")}</span>',
    body_gap=28)

order = list(slides.keys())
titles = ["1 · Couverture", "2 · Ce que prévoit la loi", "3 · Où on en est", "4 · Qui devra s'enregistrer", "5 · La démarche prévue", "6 · Déjà un numéro ?", "7 · D'ici là", "8 · Les sanctions", "9 · À retenir"]
write_all(slides, PROJ)
json.dump(canvas_json("Carrousel enregistrement national des meublés", order, titles), open(PROJ + "/canvas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
render_all(PROJ, order, work_dir("enregistrement-national", "png"))
print("ok", len(order))
