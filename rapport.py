from fonctions_principales import *
from fonctions_csv import *

def rapport_analyse(nom_fichier_csv):
  '''
  Fonction principale du logiciel : rédaction du rapport en LaTeX à partir des données analysées dans le fichier csv grâce aux autres fonctions
  :param nom_fichier_csv: nom du fichier csv à analyser
  '''
  #Transformation du csv en liste et creation de plusieurs ensembles et dictionnaires utiles ensuite
  tableau = from_csv(nom_fichier_csv)
  print(tableau)
  tableau = corriger_durees_non_entieres(tableau)
  dictio_descr = creer_dictionnaire_descriptions_taches(tableau)
  dictio_durees = creer_dictionnaire_durees_taches(tableau)
  ensemble_liaisons = creer_ensemble_liaisons(tableau)
  #Création du graphe
  #Rq : on aurait aussi pu fournir dictio_descr au lieu de dictio_durees
  graphe = creer_graphe(dictio_descr, ensemble_liaisons)

  #Calcul des dates de début min
  dictio_date_debut_min = date_debut_min(graphe, dictio_durees)
  #On récupère les noeuds de départ et d'arrivée
  noeud_depart = min(dictio_date_debut_min, key=dictio_date_debut_min.get)
  noeud_fin = max(dictio_date_debut_min, key=dictio_date_debut_min.get)
  #Calcul des dates de début max
  dictio_date_debut_max = date_debut_max(graphe, noeud_depart, noeud_fin, dictio_durees)
  
  #Calcul des chemins critiques du projet
  cc = chemin_critique(graphe, noeud_depart, noeud_fin, dictio_durees)
  liste_cc = cc[0]
  date_fin_projet_max = cc[1]
  
  with open('rapport_' + nom_fichier_csv + '.tex', 'w') as file:
    #Ouverture du fichier et écriture du code LaTeX préalable
    file.write('\\documentclass{article}\n')
    file.write('\\usepackage[utf8]{inputenc}\n')
    file.write('\\usepackage[pdf]{graphviz}\n')
    file.write('\\usepackage[autosize]{dot2texi}\n')
    file.write('\\usepackage{tikz}\n')
    file.write('\\usetikzlibrary{shapes,arrows}\n\n')
    file.write('\\title{Analyse de votre projet}\n')
    file.write('\\author{Pierre Viven, Flavien Sarafian, Liam Gibert, Yohann Saas}\n\n')
    file.write('\\begin{document}\n\n')
    file.write('\\maketitle\n\n')
  
    #Véfifier que le graphe ne contient pas de cycle
    file.write('\\section{Analyse de la faisabilité de votre projet}\n')
    v_cycle = graphe.verif_cycle()
    if v_cycle == (True):
      file.write('Aucun cycle n\'a été détecté dans le graphe lié à votre projet. Nous pouvons donc continuer l\'analyse de celui-ci.\n')
      ok = True
    else:
      file.write('Nous avons détecté la présence de un ou plusieurs cycles(s) dans le graphe lié à votre projet. Nous sommes donc dans l\'incapacité de continuer l\'analyse de celui-ci.\n')
      file.write('Voici les couples de tâches qui on posé problème :\n')
      for i in v_cycle[1]:
        file.write('\\item \\textbf{Ces tâches sont à l\'origine d\'un cycle : }' + i[0] + ' \\textbf{ et } ' + i[1] + '\n')
      file.write('\nMerci de corriger votre document csv afin que deux tâches ne dépendent pas l\'une de l\'autre réciproquement.\n')
      ok = False
    
    if ok:
      #Affichage tableau des descriptions
      file.write('\\section{Tableau des descritptions}\n\n')
      file.write('Voici le tableau des descriptions des tâches de votre projet. Il vous permet de comprendre le graphe fourni ci-après. \\\  \n          ')
      file.write('\\begin{tabular}{|l|M|}\n')
      file.write('\\hline\n')
      file.write('Acronyme&Description \\tabularnewline\n')
      file.write('\\hline\n')
      for i in dictio_descr.keys():
        file.write(str(i) + '&' + str(dictio_descr[i]) + '\\tabularnewline\n')
        file.write('\\hline\n')
      file.write('\\end{tabular}\n\n')
      
      #Affichage visuel du graphe
      file.write('\\section{Graphe de votre projet}\n')
      file.write('Voici le graphe de votre projet. Les durées indiquées entre crochets sont la date de début au plus tôt et celle au plus tard de chaque noeud. Les chemins critiques sont en rouge.\n')

      if len(ensemble_liaisons) > 30:
        scale = 0.5
      elif len(ensemble_liaisons) > 20:
        scale = 0.6
      elif len(ensemble_liaisons) > 10:
        scale = 0.8
      else:
        scale =1
      file.write('\\begin{dot2tex}[neato,mathmode, scale = ' + str(scale) +']\n')
      file.write('digraph G {node [shape=circle];\n')
     
      ensemble_noeuds_arrivee_affiches = set()
      for i in ensemble_liaisons:
        depart = i[0]
        arrivee = i[1]
        duree = dictio_durees[depart]
        
        if (arrivee == noeud_fin and est_dans_liste(liste_cc, depart)):
          #Cas où le noeud d'arrivée est le noeud de fin et l'axe fait partie d'un chemin critique
          file.write(depart + ' -> ' + arrivee + ' [label = ' + duree + ', color = red, fontcolor = red, headlabel = \"[' + str(date_debut_min(graphe, dictio_durees)[arrivee]) + ', ' + str(date_debut_max(graphe, noeud_depart, noeud_fin, dictio_durees)[arrivee]) + ']\"''];\n')        
        elif est_dans_liste(liste_cc, depart) and est_dans_liste(liste_cc, arrivee):
          #Cas où l'axe fait partie d'un chemin critique
          if (depart, arrivee) in ensemble_liaisons:
            if arrivee not in ensemble_noeuds_arrivee_affiches:
              file.write(depart + ' -> ' + arrivee + ' [label = ' + duree + ', color = red, fontcolor = red, headlabel = \"[' + str(date_debut_min(graphe, dictio_durees)[arrivee]) + ', ' + str(date_debut_max(graphe, noeud_depart, noeud_fin, dictio_durees)[arrivee]) + ']\"''];\n')
              ensemble_noeuds_arrivee_affiches.add(arrivee)
            else:
              file.write(depart + ' -> ' + arrivee + ' [label=' + duree + ', color = red, fontcolor = red];\n')
        else:
          #Cas d'un axe quelconque
          if arrivee not in ensemble_noeuds_arrivee_affiches:
            file.write(depart + ' -> ' + arrivee + ' [label = ' + duree + ', color = black, fontcolor = black, headlabel = \"[' + str(date_debut_min(graphe, dictio_durees)[arrivee]) + ', ' + str(date_debut_max(graphe, noeud_depart, noeud_fin, dictio_durees)[arrivee]) + ']\"''];\n')
            ensemble_noeuds_arrivee_affiches.add(arrivee)
          else:
            file.write(depart + ' -> ' + arrivee + ' [label=' + duree + ', color = black, fontcolor = black];\n')   

      file.write('}\n')
      file.write('\\end{dot2tex}\n\n')

      file.write('\\section{Chemin(s) critique(s) du graphe de votre projet}\n')
      file.write('Voici les tâches critiques de votre projet, affichées dans l\'ordre du/des chemin(s) critique(s) :' + '\\\\')
      for chemin in liste_cc:
        chemin = list(chemin)
        for i in chemin[:-1]:
          file.write(i + ' - ')
        file.write(noeud_fin + '\n\n')
      file.write('Leur durée est de ' + str(date_fin_projet_max) + ' unité(s) de temps (unité potentiellement renseignée dans votre tableau).\n\n Ceci signifie que le projet ne peut pas être terminé en moins de temps que cette durée. Dans une application réelle de ce projet, il ne faudrait pas que les tâches critiques (tâches intermédiaires dans ce(s) chemin(s) critique(s)) prennent du retard sous peine de retarder tout le projet.\n\n')
      file.write('Remarque : cette valeur est peut être légègement sur-évaluée car les durées de tâches non-entières ont été arrondies à l\'entier suppérieur.\n\n' + '\\\\')

      file.write('\\section{Conclusion du rapport d\'analyse}\n')
      file.write('Votre projet est réalisable. Il faut cependant prévoir un délai de ' + str(date_fin_projet_max) + ' jours pour le mener à bien.\n\n')

    #Fin du rapport
    file.write('\\end{document}\n')