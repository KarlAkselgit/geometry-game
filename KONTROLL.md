# CI kontrollimine

Kolm veakatset käivitasin GitHub Actionsis harus `experiment/ci`. Korrektse programmi tulemus pärineb `main` haru esimesest CI käivitusest.

| Katse | Oodatav tulemus | Tegelik tulemus | Selgitus |
|-------|-----------------|-----------------|----------|
| Korrektne programm | Süntaksikontroll ja käivitamine õnnestuvad. | CI õnnestus. Logis oli `Geometry Game is running!`. [Käivitus #1](https://github.com/KarlAkselgit/geometry-game/actions/runs/49995423732/job/154108802055#step:7:1) | Programm kompileerus ja lõpetas töö veatult. |
| Süntaksiviga | `Check Python syntax` ebaõnnestub ja `Run application` jäetakse vahele. | `Check Python syntax` ebaõnnestus veaga `SyntaxError: expected ':'` faili `main.py` esimesel real. `Run application` jäeti vahele. [Käivitus #2](https://github.com/KarlAkselgit/geometry-game/actions/runs/49996107467/job/154111029400#step:6:1) | Funktsiooni definitsiooni lõpust puudus koolon. `compileall` lõpetas veakoodiga 1. |
| Käitusaegne viga | Süntaksikontroll õnnestub ja `Run application` ebaõnnestub. | `Check Python syntax` õnnestus. `Run application` logis oli `ZeroDivisionError: division by zero`. [Käivitus #3](https://github.com/KarlAkselgit/geometry-game/actions/runs/49996192155/job/154111317390#step:7:1) | Avaldis `10 / 0` on süntaktiliselt korrektne. Erind tekib avaldise arvutamisel programmi käivituse ajal. |
| Loogikaviga | CI õnnestub ka siis, kui programm väljastab vale pindala. | Mõlemad sammud õnnestusid ja logis oli `Rectangle area: 9`. Õige vastus on 20. [Käivitus #4](https://github.com/KarlAkselgit/geometry-game/actions/runs/49996267775/job/154111571486#step:7:1) | Programm liitis küljepikkused. CI kontrollis, et programm lõpetaks veatult, ja väljundi väärtus jäi kontrollimata. |

Pärast katseid naasin `main` harusse ja käivitasin algse programmi. Väljund oli `Geometry Game is running!`.

## Järeldused

1. Praegune CI tuvastab süntaksivead ja käitusaegsed vead, mis ilmnevad programmi tavalisel käivitamisel ning põhjustavad veakoodi.
2. Praegune CI jätab märkamata loogikavead, mille korral programm lõpetab veatult, ning vead koodis, mis selle käivituse ajal ei käivitu.
3. Üksustestid võrdlevad funktsiooni tulemust ette teada oleva väärtusega. Näiteks võiks ristküliku pindala test kontrollida, et külgede 4 ja 5 korral on tulemus 20. Vale väärtus 9 põhjustaks testi ebaõnnestumise.
