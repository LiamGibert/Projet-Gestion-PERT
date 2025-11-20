from fonctions_principales import *
import pytest

def test_verif_cycle_sans_cycle():
  # graphe simple sans cycle
  noeuds = {"1", "2", "3"}
  arcs = {("1", "2"), ("2", "3")}
  Graphe_ss_cycle=Graphe(noeuds, arcs)
  #graphe vide
  noeuds2 = set()
  arcs2 = set()
  Graphe2=Graphe(noeuds2, arcs2)
  #Test de la fonction verif_cycle
  resultat = Graphe_ss_cycle.verif_cycle()
  resultat2 = Graphe2.verif_cycle()
  assert resultat 
  assert resultat2 

def test_verif_cycle_avec_cycle():
  #graphe simple avec cycle
  noeuds = {"1", "2", "3"}
  arcs = {("1", "2"), ("2", "3"), ("3", "1")}
  Gr_avec_cycle=Graphe(noeuds, arcs)
  #Graphe avec un long cycle
  noeuds2={"1","2","3","4","5","6"}
  arcs2={("1", "2"), ("2", "3"), ("3", "4"), ("4", "5"), ("5", "6"), ("6","1")}
  Gr_avec_cycle2=Graphe(noeuds, arcs)
  #Test de la fonction verif_cycle
  resultat = Gr_avec_cycle.verif_cycle()
  resultat2 = Gr_avec_cycle.verif_cycle()
  assert not(resultat[0])
  assert not(resultat2[0])
  assert ("1", "2") in resultat2[1] or ("2", "3") in resultat2[1] or ("3", "4") in resultat2[1] or ("5", "6") in resultat2[1] or ("4", "5") in resultat2[1] or ("6", "1") in resultat2[1]
  assert ("1", "2") in resultat[1] or ("2", "3") in resultat[1] or ("3", "1") in resultat[1]

def test_calcul_liste_chemins_simple():
  #Création d'un graphe simple
  noeuds = {"1", "2", "3"}
  arcs = {("1", "2"), ("2", "3")}
  graphe_simple=Graphe(noeuds, arcs)
  # Teste la fonction calcul_liste_chemins sur un graphe simple
  liste_des_chemins = graphe_simple.calcul_liste_chemins("1", "3", list(graphe_simple.noeuds), [], [])
  assert liste_des_chemins == [["1", "2", "3"]]

def test_calcul_liste_chemin_complexe():
  #creation graphe complexe
  noeuds = {"1","2", "3", "4"}
  arcs = {("1", "2"), ("2", "3"), ("1", "3"), ("3", "4")}
  graphe_complexe=Graphe(noeuds,arcs)
  #Création d'un Graphe complexe à plusieurs chemins
  Graphe_multi_chemins=Graphe(
      {"A", "B", "C", "D", "E", "F"},
      {("A", "B"), ("A", "C"), ("B", "D"), ("C", "D"), ("D", "E"), ("E", "F")}
  )
  # Teste la fonction calcul_liste_chemins sur un graphe plus complexe
  liste_des_chemins = graphe_complexe.calcul_liste_chemins("1", "4", list(graphe_complexe.noeuds), [], [])
  resultat_multi = Graphe_multi_chemins.calcul_liste_chemins("A", "F", list(Graphe_multi_chemins.noeuds), [], [])
  # Vérifie si certains chemins attendus sont présents dans la liste_des_chemins
  assert [["1", "2", "3", "4"],["1", "3", "4"]] == liste_des_chemins or [["1", "3", "4"],["1", "2", "3", "4"]] == liste_des_chemins
  resultat_multi_attendu1 = [["A", "B", "D", "E", "F"],["A", "C", "D", "E", "F"]]
  resultat_multi_attendu2 = [["A", "C", "D", "E", "F"],["A", "B", "D", "E", "F"]]
  assert resultat_multi == resultat_multi_attendu1 or resultat_multi == resultat_multi_attendu2

def test_creer_dictionnaire():
  # Teste la fonction creer_dictionnaire_durees_taches et creer_dictionnaire_descriptions_taches
  #création d'un tableau simple:
  tab_simple=[["Identificateur","Description","Durée","Précédente(s)"],
  ["D","Tache de debut","2"],
  ["I1","Tache intermediaire 1","1","D"],
  ["I2","Tache intermediaire 2","3","D"],
  ["I3","Tache intermediaire 3","1","D"],
  ["F","Tache de fin","2","I1 I2 I3"]]
  #création du tableau du sujet:
  tableau_sujet = [["Identificateur","Description","Durée","Précédente(s)"],
    ["PC","Permis de construire","60"],
    ["F0","Fondations","7","PC"],
    ["GE1","Passage des gaines et evacuations","3","F0"],
    ["DRC","Dalle rez de chaussée","7","GE1"],
    ["MP","Murs porteurs","14","DRC"],
    ["DP","Dalles plafond","7","MP"],
    ["GE2","Passage gaines et evacuation","3","DP"],
    ["T","Toiture","14","GE2"],
    ["F","Fenêtres","7","T"],
    ["PE","Portes extérieures","3","T C"],
    ["IE","Installation électrique et évacuation ","3","GE2"],
    ["C","Chape","7","DP"]]
  #tab vide:
  tab_vide=[]
  # Teste la fonction creer_dictionnaire_durees_taches
  resultat_sujet = creer_dictionnaire_durees_taches(tableau_sujet)
  resultat_sujet_attendu={"PC": "60", "F0": "7","GE1": "3","DRC": "7", "MP":"14","DP":"7","GE2":"3","T":"14","F":"7","PE":"3","IE":"3","C":"7",}
  resultat_simple = creer_dictionnaire_durees_taches(tab_simple)
  resultat_simple_attendu={"D" : "2","I1" : "1","I2" : "3","I3" : "1","F" : "2"}
  resultat_vide=creer_dictionnaire_durees_taches(tab_vide)
  assert resultat_vide == {}
  assert resultat_sujet == resultat_sujet_attendu
  assert resultat_simple == resultat_simple_attendu
  # Teste la fonction creer_dictionnaire_descriptions_taches
  resultat_sujet2=creer_dictionnaire_descriptions_taches(tableau_sujet)
  resultat_sujet_attendu2={"PC" : "Permis de construire","F0" : "Fondations" ,"GE1" : "Passage des gaines et evacuations" ,"DRC" : "Dalle rez de chaussée" ,"MP" : "Murs porteurs" ,"DP" : "Dalles plafond" ,"GE2" : "Passage gaines et evacuation","T" : "Toiture","F" : "Fenêtres" ,"PE" : "Portes extérieures","IE" : "Installation électrique et évacuation ","C" : "Chape"}
  resultat_simple2=creer_dictionnaire_descriptions_taches(tab_simple)
  resultat_simple_attendu2={"D" : "Tache de debut","I1" : "Tache intermediaire 1", "I2" : "Tache intermediaire 2","I3" : "Tache intermediaire 3","F" : "Tache de fin"}
  resultat_vide2=creer_dictionnaire_descriptions_taches(tab_vide)
  assert resultat_vide2 == {}
  assert resultat_sujet2 == resultat_sujet_attendu2
  assert resultat_simple2 == resultat_simple_attendu2

def test_creer_ensemble_liaisons_nouveau_tableau():
  #création tableau vide:
  tab_vide=[]
  #création tableau complexe
  tableau_nouveau_projet = [
        ["Identificateur", "Description", "Durée", "Précédente(s)"],
        ["PC", "Permis de construire", "60"],
        ["F0", "Fondations", "7", "PC"],
        ["GE1", "Passage des gaines et evacuations", "3", "F0"],
        ["DRC", "Dalle rez de chaussée", "7", "GE1"],
        ["MP", "Murs porteurs", "14", "DRC"],
        ["DP", "Dalles plafond", "7", "MP"],
        ["GE2", "Passage gaines et evacuation", "3", "DP"],
        ["T", "Toiture", "14", "GE2"],
        ["F", "Fenêtres", "7", "T"],
        ["PE", "Portes extérieures", "3", "T C"],
        ["IE", "Installation électrique et évacuation ", "3", "GE2"],
        ["C", "Chape", "7", "DP"],
        ["C1", "Carrelage du sol", "7", "C"],
        ["P", "Parquets", "7", "C"],
        ["CM", "Cloisons et menuiserie intérieure", "10", "F C1 P"],
        ["FC", "Finition des cloisons", "7", "CM"],
        ["IC", "Implantation de la cuisine", "7", "FC"],
        ["IW", "Implantation des wc", "3", "FC"],
        ["IS", "Implantation des salles de bain", "7", "FC"],
        ["PP", "Peinture des plafonds", "7", "IC IW IS"],
        ["PM", "Peinture des murs ", "7", "PP"],
        ["S", "Serrurerie ", "3", "P CM"],
        ["R1", "Revetement des sols (moquettes) ", "2", "C S"],
        ["R", "Reception de la maison ", "0.5", "PM"]
    ]
  #test de la fonction creer_ensemble_liaison
  resultat = creer_ensemble_liaisons(tableau_nouveau_projet)
  resultat_attendu = {
        ('PC', 'F0'), ('F0', 'GE1'), ('GE1', 'DRC'), ('DRC', 'MP'), ('MP', 'DP'),
        ('DP', 'GE2'), ('GE2', 'T'), ('T', 'F'), ('T', 'PE'), ('GE2', 'IE'), ('DP', 'C'),('C', 'C1'), ('C', 'P'), ('F', 'CM'), ('C1', 'CM'), ('P', 'CM'), ('CM', 'FC'),('FC', 'IC'), ('FC', 'IW'), ('FC', 'IS'), ('IC', 'PP'), ('IW', 'PP'), ('IS', 'PP'),('PP', 'PM'), ('P', 'S'), ('CM', 'S'), ('C', 'R1'), ('S', 'R1'),('PM','R'),('C','PE')
  }
  assert resultat == resultat_attendu
  resultat_vide=creer_ensemble_liaisons(tab_vide)
  assert resultat_vide == set()

def test_verif_arc():
  #graphe vide:
  graphe_vide=Graphe(set(),set())
  # Créez un graphe simple du sujet pour les tests
  graphe_simple = Graphe(
    {"D", "I1", "I2", "I3","F"},
    {("D", "I3"),("D", "I2"),("D", "I1"), ("I1", "F"),("I2", "F"),("I3", "F")}
  )
  # Teste la fonction verif_arc avec le graphe simple
  resultat1 = verif_arc(graphe_simple, "D", "I1", None)
  assert resultat1 
  resultat2 = verif_arc(graphe_simple, "D", "F", None)
  assert resultat2 
  resultat3 = verif_arc(graphe_simple, "I3", "F", None)
  assert resultat3 
  resultat4 = verif_arc(graphe_simple, "F", "D", None)
  assert not(resultat4) 
  resultat5 = verif_arc(graphe_vide, "D", "I1", None)
  assert not(resultat5)


def test_chemin_critique():
  # Créez un graphe simple du sujet pour les tests
  graphe_simple = Graphe(
        {"D", "I1", "I2", "I3","F"},
        {("D", "I3"),("D", "I2"),("D", "I1"), ("I1", "F"),("I2", "F"),("I3", "F")}
    )
  dictio_durees_simple = {
      "D": 2,
      "I1": 1,
      "I2": 3,
      "I3":2,
      "F":2,
   }
  # Teste la fonction chemin_critique avec le graphe simple
  resultat_simple = chemin_critique(graphe_simple, "D", "F", dictio_durees_simple)
  resultat_simple_attendu = ([['D', 'I2','F']],7 )
  assert resultat_simple == resultat_simple_attendu

def test_parcours_en_profondeur():
  # Créez un graphe simple du sujet  pour les tests
  graphe_simple = Graphe(
      {"D", "I1", "I2", "I3","F"},
      {("D", "I3"),("D", "I2"),("D", "I1"), ("I1", "F"),("I2", "F"),("I3", "F")}
  )
  # Teste la fonction parcours_en_profondeur avec le graphe simple
  resultat_attendu = parcours_en_profondeur(graphe_simple, "D")
  r1 = ["D", "I2", "I3", "I1", "F"]
  r2 = ["D", "I2", "I1", "I3", "F"]
  r3 = ["D", "I1", "I2", "I3", "F"]
  r4 = ["D", "I1", "I3", "I2", "F"]
  r5 = ["D", "I3", "I2", "I1", "F"]
  r6 = ["D", "I3", "I1", "I2", "F"]
  assert resultat_attendu in [r1, r2, r3, r4, r5, r6]
  
def test_tri_des_noeuds():
  # Créez un graphe simple du sujet pour les tests
  graphe_simple = Graphe(
      {"D", "I1", "I2", "I3","F"},
      {("D", "I3"),("D", "I2"),("D", "I1"), ("I1", "F"),("I2", "F"),("I3", "F")}
  )
  # Teste la fonction tri_des_noeuds avec le graphe simple
  resultat_simple = tri_des_noeuds(graphe_simple)
  resultat1 = ["D", "I2", "I3", "I1", "F"]
  resultat2 = ["D", "I2", "I1", "I3", "F"]
  resultat3 = ["D", "I1", "I2", "I3", "F"]
  resultat4 = ["D", "I1", "I3", "I2", "F"]
  resultat5 = ["D", "I3", "I2", "I1", "F"]
  resultat6 = ["D", "I3", "I1", "I2", "F"]
  assert resultat_simple in [resultat1,resultat2,resultat3,resultat4,resultat5,resultat6]

def test_date_debut_min():
  # Créez un graphe simple du sujet pour les tests
  graphe_simple = Graphe(
    {"D", "I1", "I2", "I3","F"},
    {("D", "I3"),("D", "I2"),("D", "I1"), ("I1", "F"),("I2", "F"),("I3", "F")}
  )
  dictio_durees_simple = {
    "D":2,
    "I1":1,
    "I2":3,
    "I3":2,
    "F":2,
  }
  # Teste la fonction date_debut_min avec le graphe simple
  resultat_simple = date_debut_min(graphe_simple, dictio_durees_simple)
  resultat_simple_attendu = {"D": 0, "I1": 2, "I2": 2, "I3": 2, "F": 5}
  assert resultat_simple == resultat_simple_attendu

def test_date_debut_max():
  # Crée un graphe simple du sujet pour les tests
  graphe_simple = Graphe(
    {"D", "I1", "I2", "I3","F"},
    {("D", "I3"),("D", "I2"),("D", "I1"), ("I1", "F"),("I2", "F"),("I3", "F")}
  )
  dictio_durees_simple = {
    "D":2,
    "I1":1,
    "I2":3,
    "I3":2,
    "F":2,
  }
  # Teste la fonction date_debut_max avec le graphe simple
  resultat_simple = date_debut_max(graphe_simple, "D", "F", dictio_durees_simple)
  resultat_simple_attendu = {"D": 0, "I1": 4, "I2": 2, "I3": 3, "F": 5}
  assert resultat_simple == resultat_simple_attendu


def test_correction_durees_tableau():
  '''
  Teste la fonction correction_durees_tableau avec un tableau erroné simple
  '''
  tab_liste = [
    ["Identificateur", "Description", "Durée", "Précédente(s)"],
    ["PC", "Permis de construire", "0.45"],
    ["F0", "Fondations", "1.3", "PC"]]
  tab_liste_corrigee = [
    ["Identificateur", "Description", "Durée", "Précédente(s)"],
    ["PC", "Permis de construire", "1"],
    ["F0", "Fondations", "2", "PC"]]
  assert corriger_durees_non_entieres(tab_liste) == tab_liste_corrigee