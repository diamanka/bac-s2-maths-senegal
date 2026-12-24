# -*- coding: utf-8 -*-
"""Repères grammaticaux visuels bilingues, repris des exemples locaux déjà relus."""
from html import escape as E
from .modele import fig
from .premiere_svt_complements import svg

R={
"arabe-phrase-date-nombres":("Reconnaître le type de phrase",[
("Phrase nominale : nom et prédicat","المدرسةُ مفتوحةٌ"),
("Phrase verbale : verbe, sujet et objet","فتحَ الحارسُ البابَ"),
("Exprimer un jour et une date","اليومُ الاثنينُ، الخامسُ من أكتوبرَ"),
("Lire des nombres : zéro, dix, vingt, cent","صفر، عشرة، عشرون، مئة")]),
"arabe-nombres-tamyiz":("Le nombre et le nom compté",[
("Trois : nom au pluriel génitif","ثلاثةُ أولادٍ"),
("Onze : nom au singulier accusatif","أحدَ عشرَ كتابًا"),
("Cent : nom au singulier génitif","مئةُ تلميذٍ"),
("Ordinal : accord avec le nom","الصفحةُ الثانيةُ")]),
"arabe-objet-absolu":("Trois fonctions du complément absolu",[
("Renforcer l’action","اجتهدَ اجتهادًا"),
("Préciser la manière","قرأَ قراءةً جيّدةً"),
("Indiquer le nombre de fois","قفزَ قفزتينِ")]),
"arabe-vocatif":("Le vocatif : repérer la construction",[
("Nom propre : finale de nominatif","يا محمدُ"),
("Indéfini visé : finale de nominatif","يا طالبُ"),
("Indéfini non visé : accusatif","يا طالبًا"),
("Annexion : accusatif du premier nom","يا طالبَ العلمِ")]),
"arabe-comparaison-exclamation":("Quatre constructions à distinguer",[
("Comparatif suivi de min","هذا الكتابُ أكبرُ من ذلك الكتابِ"),
("Superlatif en annexion","هذا أفضلُ كتابٍ"),
("Exclamation : premier modèle","ما أجملَ الحديقةَ!"),
("Exclamation : second modèle","أجملْ بالحديقةِ!")]),
"arabe-hal":("L’état concomitant : quatre accords",[
("Masculin singulier","عادَ الطالبُ مسرورًا"),
("Féminin singulier","عادتِ الطالبةُ مسرورةً"),
("Duel masculin","عادَ الطالبانِ مسرورَينِ"),
("Pluriel masculin","عادَ الطلابُ مسرورينَ")]),
"arabe-relatifs-condition":("Préciser, conditionner, envisager",[
("Relatif masculin singulier","الذي"),
("Relatif féminin singulier","التي"),
("Condition avec in","إن تدرسْ تنجحْ"),
("Hypothèse contrefactuelle avec law","لو اجتهدَ لنجحَ")]),
"arabe-subjonctif":("L’inaccompli à l’accusatif",[
("Énoncé simple : finale en ḍamma","يكتبُ التلميذُ"),
("Volonté : après an","يريدُ أنْ يكتبَ"),
("Négation future : après lan","لنْ يكتبَ"),
("Cinq verbes : suppression du nūn","لنْ يكتبوا")]),
"arabe-jussif-imperatif":("Jussif, défense et impératif",[
("Après lam : verbe régulier","لم يكتبْ"),
("Après lam : cinq verbes","لم يكتبوا"),
("Défense","لا تُهمِلْ"),
("Impératif adressé à une personne","اكتبْ")]),
"arabe-verbes-formes":("Radicales et formes augmentées",[
("Forme I : verbe simple","كَتَبَ"),
("Forme II : gémination","عَلَّمَ"),
("Forme IV : préfixe hamza","أَكْرَمَ"),
("Forme X : ajout caractéristique","اِسْتَخْدَمَ")]),
"arabe-masdar":("Maṣdar : des modèles réguliers",[
("Forme II","تَفْعِيل"),
("Forme IV","إِفْعَال"),
("Forme V","تَفَعُّل"),
("Forme X","اِسْتِفْعَال")]),
"arabe-participes-derives":("Participes : comparer les voyelles",[
("Forme II : participe actif","مُعَلِّم"),
("Forme II : participe passif","مُعَلَّم"),
("Forme IV : participe actif","مُكْرِم"),
("Forme IV : participe passif","مُكْرَم")]),
"arabe-auteurs-lecture":("Deux auteurs, deux textes à situer",[
("Ahmed Shawqi : auteur","أحمد شوقي"),
("Le renard et le coq : titre de la fable","الثعلب والديك"),
("Khali Madiakhaté Kala : auteur","القاضي مجخت كل"),
("Évocation du Cayor : titre du texte","وصف بلاد كجور")])
}

def diagramme(title,rows):
    # Le texte reste du texte, en direction RTL explicite, sans image distante.
    # Les exemples sont également disponibles en HTML dans les repères grammaticaux.
    h=32+len(rows)*73
    b=f'<text x="180" y="20" text-anchor="middle" font-size="13" font-weight="800" fill="#203650">{E(title)}</text>'
    colors=['#dcebf7','#e8f3e5','#fff1d2','#ede6fa']
    for i,(label,example) in enumerate(rows):
        y=31+i*73
        b+=f'<rect x="14" y="{y}" width="332" height="65" rx="8" fill="{colors[i%4]}" stroke="#60788e"/><text x="180" y="{y+19}" text-anchor="middle" font-size="12" font-weight="700" fill="#203650">{E(label)}</text><text x="180" y="{y+48}" text-anchor="middle" direction="rtl" unicode-bidi="embed" xml:lang="ar" font-family="Noto Naskh Arabic, Noto Sans Arabic, Arial, sans-serif" font-size="19" font-weight="650" fill="#203650">{E(example)}</text>'
    return fig(svg(title,b,h),"Repères de révision repris des exemples du cours. Les formes sont aussi disponibles en texte arabe sélectionnable dans le tableau de la fiche.")

def enrichir(courses):
    for c in courses:
        title,rows=R[c['slug']]
        c['sections'].append(("Repères visuels : formes à comparer",diagramme(title,rows)))
