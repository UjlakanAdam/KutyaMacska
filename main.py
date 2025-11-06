"""szeretném tárolni a kutyákról a nevüket, korukat, nemüket, szín, be van-e oltva, fajta."""

kutya_nev=["Morzsa", "Dézi", "Luna", "Dobi"]
kutya_kor=[12,13,13,6]
kutya_nem=[1,0,0,0]

"""ki akarjuk íírni a kutya adatait"""

print(kutya_nev[1], kutya_kor[1],kutya_nem[1])
"""összertartozó adathalmaz más adatszerkezet kell hozzá, ezeket az adatokat együtt akarom kezelni,- egységbe zájuk az összetarozó adatokat"""

"""ezeken az adatokon műveleteket végrehajtani"""
"""kívülről csak ellenőrzött módon lehet hozzáférni az adatokhoz"""
"""OSZTÁLY - class"""

"""osztály - sablon, vagy modell, tervrajz ami alapján majd a konrkrét objektumot legyártja"""

from Kutya import Kutya
from Macska import Macska

kutya1=Kutya("Morzsa",13,1)
kutya2=Kutya("Dézi",13,1)
kutya3=Kutya("Luna",13,0)
kutya4=Kutya("Dobi",6,1)

""""kutya1, kutya2 konkrét egyed előfordulások, az osztály példányosításakor jönnek létre
kutya példány
példányosításkor lefut az osztály konstruktora"""

print(kutya1.nev, kutya1.kor, kutya1.nem)


print(kutya1.ugat_e())
"""ha ugat a kutya (True-t kaptunk, akkor etessük meg, azaz növeljük meg az evett adattag értékét)"""
ehes_e=kutya1.ugat_e()
if ehes_e:
    kutya1.etetes(10)

print(kutya1.ugat_e())
print(kutya1.nev,kutya1.holvan())
print(kutya2.nev,kutya2.holvan())

"""legyenek macskáink
Ha egy macska és egy kutya közel kerül egymáshot, akkor a kutya ugat a macska meg nyávog"""

macska1=Macska("macska")
poz=kutya2.holvan()
print(kutya2.nev,poz)
print(macska1.nev,macska1.nyavog(poz))

