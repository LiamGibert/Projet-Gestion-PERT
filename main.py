import os
from rapport import *

def main():
  ecran_acceuil()
  ok = False
  while ok is False:
    print()
    nom_fichier = str(input('Saisissez le nom d\'un fichier .csv à analyser. Celui-ci doit être présent dans le même répertoire que le programme. Merci de ne pas écrire l\'extention (.csv) dans le nom de votre fichier : '))
    if os.path.isfile(nom_fichier + '.csv'):
      rapport_analyse(nom_fichier)
      print()
      print('Le rapport d\'analyse a été créé dans le dossier courant. Pour le constulter, téléchargez-le et ouvrez-le dans un éditeur LaTeX (ex : Overleaf)')
      print()
      rep = str(input('Tapez q pour quitter, ou n\'importe quelle touche pour analyser un autre fichier : '))
      if rep == 'q':
        ok = True
    else:
      print()
      print('Le fichier n\'existe pas. Merci de réessayer')
  print()
  print('Merci d\'avoir utilisé notre service. A bientôt !')

def ecran_acceuil():
  '''
  Affiche un ecran d'accueil non interactif (une seule fois par exécution du programme)
  '''
  print()
  print('       ==== Analyse P.E.R.T ====')
  print('       |          Par          |')
  print('       |   Flavien Sarafian    |')
  print('       |     Pierre Viven      |')
  print('       |      Liam Gibert      |')
  print('       |      Yohann Saas      |')
  print('       =========================')
  print() 


if __name__ == '__main__':
  main()

    


