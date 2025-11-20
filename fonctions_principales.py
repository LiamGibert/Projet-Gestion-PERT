from __future__ import annotations
from fonctions_csv import *
from math import ceil #Pour arrondir des floats à l'entier supérieur
import math
import ast

class Graphe:
    def __init__(self, noeuds : set [str] , arcs : set [tuple [str, str]] ) -> None:
        '''
        Initialise un objet Graphe
        :param noeuds : ensemble de noeuds
        :param arcs : ensemble d\'arcs
        '''
        self.noeuds = noeuds
        self.adj = { n : [a[1] for a in arcs if a[0] == n] for n in noeuds }
        self.prec = { n : [a[0] for a in arcs if a[1] == n] for n in noeuds }

    def verif_cycle(self):
      '''
      Vérifie si le graphe contient ou pas des cycles
      :return: un tuple contenant le bouléen False si le graphe ne contient pas de cycles et True ainsi que la liste des noeuds concernés sinon 
      '''
      couples_reciproques = []
      for n1 in self.noeuds:
          for n2 in self.noeuds:
              if verif_arc(self, n1, n2, None) and verif_arc(self, n2, n1, None) and n1 != n2:
                  couples_reciproques.append((n1,n2))
                  return (False, couples_reciproques)
      return (True)

    def calcul_liste_chemins(self, depart, arrivee, liste_noeud_a_visiter, chemin, liste_des_chemins):
      '''
      Calcule tous les chemins entre deux noeuds
      :param depart: le noeud de départ
      :param arrivee: le noeud d\'arrivée
      :param visites: la liste des noeuds visités
      :param chemin: le chemin courant
      :param liste_des_chemins: la liste des chemins
      :return: la liste des chemins
      '''
      liste_noeud_a_visiter.remove(depart)
      chemin.append(depart)
      if depart == arrivee:
          liste_des_chemins.append(chemin.copy())
      else:
        for i in self.adj[depart]:
            if i in liste_noeud_a_visiter:
              self.calcul_liste_chemins(i, arrivee, liste_noeud_a_visiter, chemin, liste_des_chemins)
      chemin.pop()
      liste_noeud_a_visiter.append(depart)
      return liste_des_chemins

def creer_dictionnaire_durees_taches(tableau: list[list[str]]):
  '''
  Renvoie un dictionnaire dont les clés sont les tâches et les valeurs sont les durées associées
  :param tableau: tableau contenant les informations sur chaque tâche renseignée
  :return dictionnaire_taches: un dictionnaire dont les clés sont les tâches et les valeurs sont les durees associées
  '''
  dictionnaire_durees_taches = {}
  for ligne in tableau[1:]: #On saute la première ligne (en-tête)
    tache = ligne[0]
    duree = ligne[2]
    dictionnaire_durees_taches[tache] = duree
  return dictionnaire_durees_taches

def creer_dictionnaire_descriptions_taches(tableau: list[list[str]]):
  '''
  Renvoie un dictionnaire dont les clés sont les tâches et les valeurs sont les durées associées
  :param tableau: tableau contenant les informations sur chaque tâche renseignée
  :return dictionnaire_taches: un dictionnaire dont les clés sont les tâches et les valeurs sont les durees associées
  '''
  dictionnaire_taches = {}
  for ligne in tableau[1:]: #On saute la première ligne (en-tête)
    tache = ligne[0]
    duree = ligne[1]
    dictionnaire_taches[tache] = duree
  return dictionnaire_taches
    
def creer_ensemble_liaisons(tableau):
  '''
  Renvoie un ensemble de doublets contenant chaque tâche et la tâche qui la suit dans l'ordre chronologique
  :param tableau: tableau contenant les informations du projet
  :return: un ensemble de doublets de la forme ('point de départ', 'point d'arrivée')
  '''
  ensemble_liaisons = set()
  #On saute la première ligne (en-tête)
  for ligne in tableau[1:]:
    arrivee = ligne[0]    
    #On vérifie que la tâche n'est pas une tâche initiale (pas de parent)
    if ligne[-1] != ligne[2]:
      liste_departs = ligne[3].split(' ')
      for i in liste_departs:
        ensemble_liaisons.add((i, arrivee))
  return ensemble_liaisons

def creer_graphe(dictio_taches, ensemble_liaisons):
  '''
  Cree un graphe à partir des deux ensembles d\'informations
  :param tableau: tableau contenant les informations relatives aux tâches du projet
  :return: graphe
  '''
  ensemble_noms = set(dictio_taches.keys())
  graphe = Graphe(ensemble_noms, ensemble_liaisons)
  return graphe

def verif_arc(graphe, n1, n2, liste_noeuds_a_verifier):
  '''
  Verifie s'il existe un arc orienté entre deux noeuds
  Rq : Il faut fournir None à l\'initialisation pour liste_noeuds_a_verifier
  :param graphe: classe Graphe
  :param n1: noeud de départ
  :param n2: noeud d'arrivée
  :param liste_noeuds_a_verifier: liste de noeuds à vérifier
  :return: True si l'arc existe, False sinon
  '''
  if liste_noeuds_a_verifier is None:
      # On crée une liste de tous les noeuds du graphe
      liste_noeuds_a_verifier = list(graphe.noeuds)

  if n1 == n2:
      return True
  elif not liste_noeuds_a_verifier:
      return False
  else:
      liste_noeuds_a_verifier.remove(n1)
      for i in graphe.adj[n1]:
          if i in liste_noeuds_a_verifier and verif_arc(graphe, i, n2, liste_noeuds_a_verifier):
              return True
      return False

def parcours_en_profondeur (graphe, depart, noeuds_visites = set(), noeuds_tries = []) :
    '''
    Parcours en profondeurs du graphe depuis le noeud depart
    :param graphe: classe Graphe
    :param depart: noeud de départ
    :param noeuds_visites: noeuds déjà explorés
    :param noeuds_tries: liste des noeuds triée avant la fonction
    :return noeuds_tries: liste des noeuds triés à l'issue de la fonction
    '''
    noeuds_visites.add(depart)
    for i in graphe.adj[depart] :
        if i not in noeuds_visites:
            parcours_en_profondeur(graphe, i, noeuds_visites, noeuds_tries)
    noeuds_tries.insert(0,depart)
    return noeuds_tries

def chemin_critique(graphe, depart, arrivee, dictio_durees):
  '''
  Calcule le chemin critique entre deux noeuds (durée la plus longue pour arriver d\'un noeud à un autre)
  :param graphe: classe Graphe
  :param depart: noeud de départ
  :param arrivee: noeud d'arrivée
  :param dictio_durees: dictionnaire des durées des tâches
  :return: doublet avec comme premier élément une liste contenant les chemins critiques sous forme de listes et comme deuxième élément la durée de ces chemins critiques
  '''
  dictio_sommes = {}
  #On crée une liste de tous les noeuds du graphe
  liste_noeuds = list(graphe.noeuds)
  liste_des_chemins = graphe.calcul_liste_chemins(depart, arrivee, liste_noeuds, [], [])
  for chemin in liste_des_chemins:
    somme = 0
    for noeud in chemin:
      somme += int(dictio_durees[noeud])
    dictio_sommes.update({str(chemin) : somme})
    temps_max = max(dictio_sommes.values())
  critique = [key for key, value in dictio_sommes.items() if value == temps_max]
  critique_liste = [ast.literal_eval(key) for key in critique]
  return (critique_liste, temps_max)

def tri_des_noeuds(graphe):
    '''
    Trie le graphe en fonction de son ordre topologique
    :param graphe: graphe à trier
    :return: graphe trié dans une liste
    '''
    noeuds_visites = set()
    noeuds_tries = []
    for i in graphe.noeuds:
        if i not in noeuds_visites:
            parcours_en_profondeur(graphe, i, noeuds_visites, noeuds_tries)
    return noeuds_tries

def date_debut_min(graphe, dictio_durees):
  '''
  Renvoie les dates au plus tot des tâches du graphe
  :param graphe: le graphe dont on veut les dates au plus tot
  :param dictio_durees: le dictionnaire des durées des tâches 
  :return: dictionnaire contenant les dates au plus tot des tâches du graphe
  '''
  dictio_dates = {}
  for i in graphe.noeuds:
    dictio_dates[i] = 0
    liste_noeuds = tri_des_noeuds(graphe)
  for noeud in liste_noeuds:
    for noeud_adj in graphe.adj[noeud]:
      if dictio_dates[noeud] + int(dictio_durees[noeud]) > dictio_dates[noeud_adj]:
        dictio_dates[noeud_adj] = dictio_dates[noeud] + int(dictio_durees[noeud])        
  return dictio_dates

def date_debut_max(graphe, depart, arrivee, dictio_durees):
  '''
  Renvoie les dates au plus tard des tâches du graphe
  :param graphe: le graphe dont on veut les dates au plus tard pour chaque noeud
  :param debut: le noeud de départ
  :param fin: le noeud d\'arrivée
  :param dictio_durees: le dictionnaire des durées de chaque tâche
  :return: dictionnaire contenant les dates au plus tard des tâches du graphe
  '''
  dictio_dates = {}
  date_fin_projet_max = chemin_critique(graphe, depart, arrivee, dictio_durees)[1] 
  for noeud in graphe.noeuds:
    dictio_dates[noeud] = date_fin_projet_max - int(dictio_durees[arrivee])
  liste_noeuds = tri_des_noeuds(graphe)
  liste_noeuds.reverse()
  for noeud in liste_noeuds:
    for noeud_prec in graphe.prec[noeud]:
      if dictio_dates[noeud_prec] > dictio_dates[noeud] - int(dictio_durees[noeud_prec]):
        dictio_dates[noeud_prec] = dictio_dates[noeud] - int(dictio_durees[noeud_prec]) 
  return dictio_dates

def corriger_durees_non_entieres(tableau):
  '''
  Corrige les durées des tâches non entières
  :param tableau: le tableau contenant les durees des tâches
  :return: tableau contenant les durées des tâches corrigées
  '''
  for lignes in tableau[1:]:
    try:
      ligne = [[item] for item in lignes]

      x = int(ligne[2][0])
      if len(ligne[2])>1:
        if ligne[2][1]=="jours":
          x=x*1
        elif ligne[2][1]=="semaines":
          x=x*7
        elif ligne[2][1]=="mois":
          x=x*30
      ligne[2][0] = str(math.ceil(x))
      lignes[2] = ligne[2][0]
    except ValueError:

      l=ligne[2][0].split()
      
      x = float(l[0])
      x=math.ceil(x)
      if len(l)>1:
        if l[1]=="jours":
          x=x*1
        elif l[1]=="semaines":
          x=x*7
        elif l[1]=="mois":
          x=x*30
      l[0] = str(math.ceil(x))
      lignes[2] = l[0]
  return tableau

def est_dans_liste(liste, element):
  '''
  Vérifie si un élément est dans une liste
  :param liste: la liste dans laquelle on cherche l\'élément
  :param element: l\'élément à chercher
  :return: True si l\'élément est dans la liste, False sinon
  '''
  for sous_liste in liste:
    if element in sous_liste:
        return True
  return False