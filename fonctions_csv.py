import csv

def from_csv(nom_fichier: str) -> list[list[str]]:
  '''
  Fonction donnée dans le sujet permettant de transformer un fichier .csv en une liste de listes de str
  :param nom_fichier: nom du fichier .csv à transformer
  :return: liste de listes de str
  '''
  with open(nom_fichier + '.csv', 'r', encoding="utf-8") as csv_file:
      csv_reader = csv.reader(csv_file, delimiter=',', quoting=csv.QUOTE_ALL)
      l = []
      for r in csv_reader:
          l.append(r)
      return l