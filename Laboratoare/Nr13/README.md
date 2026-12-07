# Laboratorul 13 — with si pytest

## Lucrarea A

Din folderul `lab 13`:

```powershell
python -m arsenal.forensics.amprente arsenal/forensics/probe
python -m pytest -q arsenal/forensics/test_amprente.py
```

Unealta detecteaza PNG, PDF si ZIP dupa magic bytes, citeste fisierele
cu `with open(..., "rb")` si afiseaza primele 16 caractere din SHA-256.
Scanarea este ordonata dupa nume si ignora subfolderele.
Cele trei teste verifica tipurile, amprenta PNG si rezultatele scanarii.
Exercitiul optional `amprente_lenes` foloseste `yield`; echivalenta cu
scanarea obisnuita este verificata in testul de scanare.

## Lucrarea B

```powershell
cd reparare
python -m pytest -q
```

Reparatii efectuate pe rand, cu rularea suitei dupa fiecare:

1. `return "necunoscut"` mutat dupa bucla: de la 3 esecuri la 1 test trecut.
2. Deschiderea in mod binar `"rb"`: 2 teste trecute; ramane amprenta prea scurta.
3. Lungimea amprentei schimbata din 8 in 16 caractere: 3 teste trecute.

Testele si probele din `reparare` sunt identice cu cele din arhiva furnizata.
Folderul `start` pastreaza materialele initiale, inclusiv codul cu greseli;
de aceea suitele se ruleaza separat cu comenzile de mai sus.

`with` inchide fisierul inclusiv daca apare o exceptie in bloc.
Modul `rb` pastreaza octetii originali, necesari pentru semnaturi si SHA-256.
Testele compara rezultate exacte, astfel incat o implementare gresita sa pice.

Pentru predare, copiaza `arsenal/forensics` si `reparare` in depozitul de curs.
Publicarea prin Git se face din acel depozit, dupa verificarea modificarilor.
