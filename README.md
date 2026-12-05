# NapiFókusz 1.1

Magyar nyelvű, mobilbarát hírgyűjtő GitHub Pagesre. Hat forrás: M4 Sport Boxutca, Index, Telex, GS Plus, VOX, Fűzővel kifelé!. Forrásonként 5 ellenőrzött cikk a cél. Az elmúlt 24 óra az elsődleges; szükség esetén legfeljebb 7 napos cikkekkel egészül ki a válogatás, a felületen külön jelölve. Ha nincs öt ellenőrzött cikk, kevesebb jelenik meg. A Boxutca tartalékforrása a Formula.hu F1 rovata; a tényleges kiadó minden kártyán szerepel. A cikkekhez 5–10 mondatos, önálló magyar AI-kivonatok készülnek. A 14 utolsó kiadás visszanézhető.

## Telepítés

1. Hozz létre egy új, **Public** GitHub repositoryt (javasolt név: `napifokusz`).
2. A csomag teljes tartalmát másold a repository gyökerébe, a rejtett `.github` mappával együtt. A fő ág neve `main`.
3. A repository **Settings → Pages → Build and deployment → Source** mezőjében válaszd a **GitHub Actions** lehetőséget.
4. Az **Actions → Napi hírek és közzététel → Run workflow → Run workflow** gombbal indítsd az első gyűjtést.
5. A zöld sikeres deploy után a pontos URL az Actions futásban és a Settings → Pages oldalon látható.

Az automatikus futás naponta 05:17 UTC körül, magyar idő szerint télen 06:17-kor, nyáron 07:17-kor indul. A GitHub a futást késleltetheti; hosszú inaktivitáskor az ütemezés kikapcsolhat. Újraindítás: Actions. Kézi frissítés bármikor indítható.

## AI és költségek

A GitHub Actions standard Linux futtatóján az Ollama futtatja a Qwen3 4B Instruct modellt. Nem használ API-kulcsot, előfizetést vagy fizetős AI-végpontot. A standard nyilvános GitHub Actions futtatás ingyenes. A hat forrást külön GitHub Actions matrix-futtatók dolgozzák fel párhuzamosan; az archívumba mentés és a közzététel egyetlen külön feladatban történik. Minden gép letöltheti a modellt, de az elmúlt 14 kiadás érvényes összefoglalóit újrahasznosítjuk. A tényleges futásidő a futtatóktól és az elérhető cikkektől függ. Az AI nyelvi minősége és a tényszerűség nem garantálható. Hibás hosszúságú vagy hosszú szó szerinti egyezést tartalmazó kivonat elutasításra kerül.

## Adatgyűjtés

A program a források nyilvános címlapjait és RSS-hírcsatornáit olvassa, ellenőrzi a robots.txt szabályait, az elérhető dátumot és az olvasható cikk tartalmát. Ha a dátum nem igazolható, a cikk kimarad. Nem kerül meg fizetőfalakat vagy hozzáférés-korlátozást. A teljes cikkszövegek nem kerülnek a repositoryba. A címlap rangsorolása heurisztika, nem emberi szerkesztői válogatás. Ha az Index átirányít a dex.hu címre, azt az adapter elfogadja. Egy forrás elérhetetlensége nem akadályozza a többiek feldolgozását. Ha egyetlen érvényes összefoglaló sem készül, a korábbi kiadás marad elérhető. A felületen az adatok korát feltüntetjük.

A nyilvános források HTML-szerkezete változhat, a forrásadapterek karbantartást igényelhetnek. A források tartalomfelhasználási feltételeit nyilvános üzemeltetés előtt ellenőrizni kell.

## Fejlesztés

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests
python -m http.server 8000 --directory site
```

A gyűjtés helyben futó Ollama szerver és a `qwen3:4b-instruct` modell mellett indítható:

```sh
ollama pull qwen3:4b-instruct
python scripts/update.py
```

A `site/data/latest.json` kezdetben üres; nincsenek kitalált hírek. A GitHub Actions futás állítja elő a tényleges adatokat. Az API-kulcs mentes modell a futtató gépen dolgozik, a webböngésző csak a publikált JSON-adatot olvassa.

### Első ellenőrzés

A 2026. december 5-i próbán az Index, Telex, GS Plus, VOX és Fűzővel kifelé! címlapjáról sikerült cikkjelölteket gyűjteni és egy-egy friss cikk szövegét kinyerni. Az M4 Sport lekérése 403-as hibával meghiúsult, ezért a rendszer jelzi a hozzáférési hibát. Az első GitHub Actions futás sikeresen elkészített 12 összefoglalót. A Formula.hu elérhetőségét és F1-cikkszerkezetét a következő fejlesztés során ellenőriztük. A JavaScript szintaktikája és a Python egységtesztek ellenőrzöttek; az interaktív böngészős teszt a hiányzó helyi böngésző miatt nem futott le.
