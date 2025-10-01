# Informații despre alocările de numere de telefon (România)

## Extractor de licențe de numerotație de pe site-ul ANCOM
Scriptul `main.py` extrage pdf-urile care indică blocurile de numere de telefon alocate firmelor telecom de pe [secțiunea relevantă din site-ul ANCOM](https://www.ancom.ro/resurse-de-numerotatie_218) și salvează într-un PDF `{FIRMA}-ALOCARI.PDF` specific unei companii toate PDF-urile cu alocările firmei.

Unele firme au intrări cu mici diferențe (punct final lipsă, diacritice lipsă).
Scriptul nu repară aceste erori.

Presupunem (valabil la momentul extragerii datelor, 29/09/2025) că:
- sunt doar 2 pagini de intrări
- toate intrările sunt *în vigoare*.

Este probabil ca scriptul să se lovească de rate limiting-ul site-ului ANCOM.
Așteptați puțin și rulați-l din nou.
Script-ul va countinua de unde a rămas (pe baza unor fișiere salvate în directorul în care rulează).
