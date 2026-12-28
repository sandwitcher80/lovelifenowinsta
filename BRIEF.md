# Redaktions-Playbook @jens.lovelifenow (LoveLifeNow)

Ziel: In wenigen Wochen mehr NEUE Follower durch Karussells. Keine Garantie, aber alles auf Reichweite, Speichern und Teilen optimiert.
Sprache: Deutsch, du-Ansprache, warm, kurz, keine Heilversprechen. Quelle auf Slides nur "@jens.lovelifenow" (kein Podcast-Hinweis).

## Marke
Royalblau #2D5AAA, Blush #F8EEE8, Navy #1B3470, Hellblau #DCE6F5, weisses Hoehenlinien-Muster, runde Sans, kursive Serif im Button.
Rendern: `python3 tools/render.py specs/<datum-slug>.json` (siehe Docstring in tools/render.py). Pattern-Offset `start` je Post um 6 erhoehen (letzter Wert in calendar.md).
Layout je Woche variieren: Schritt-Karussell, Mythos/Fakt, Checkliste mit 01/02/03, Einzelzitat in Serif, grosse Frage, Palette wechseln (BL/BS, NV/LB), Muster zoomen.

## QUELLENREGEL (vorrangig, Jens 22.11.): Podcast-Transkripte zuerst
Jens will, dass JEDER Beitrag vor allem aus den Texten seines Podcasts "Hier und Jens" entsteht (Geschichten, Baustellen, Fragen, Aussagen, Uebungen). Vorgehen: (1) Transkript-Index und passende Folgen lesen (privat in Dropbox /Instakram/Transkripte/: index.md, folge_NN.txt; sonst Themenbank_Hier_und_Jens.md), (2) daraus eine konkrete Aussage/Geschichte/Frage/Baustelle von Jens waehlen, (3) in seiner Wortwahl und Du-Ansprache formulieren, (4) Quell-Folge in calendar.md notieren. Allgemeinwissen nur ergaenzend (max. 1 von 4 Beitraegen ohne Transkript-Bezug). Auf Slides/Captions NIE den Podcast erwaehnen, nur @jens.lovelifenow. Sehr Persoenliches (Gesundheit, Depression, Beziehungen, Tantra/Massage) nur mit ausdruecklicher Freigabe von Jens und ohne Namen Dritter. Zitate nicht woertlich ungeprueft uebernehmen: Transkript ist Rohtext (Fuellwoerter, Fehler), sinngemaess glaetten.

## Themen (Rotation)
Breathwork, Hypnose, luzides Traeumen, Achtsamkeit/Gefuehle, Nervensystem/Stress, Impro/Leichtigkeit ("Ja, und"), Schlaf, Lampenfieber, Persoenliches (nur mit Fotos/Geschichten von Jens). Events (Sessions, Erstgespraech) hoechstens jeder 4.-5. Beitrag als Haupt-CTA, sonst 1 Zeile in der Caption.
HAUPTQUELLE sind Jens' Podcast-Transkripte (privat in Dropbox: /Instakram/Transkripte/, dort Themenbank_Hier_und_Jens.md und, sobald von Jens abgelegt, die komplette Transkript-Datei; NIE ins Repo legen, Repo ist oeffentlich). Neue Beitraege zuerst aus den Transkripten ableiten (Haken, Geschichte/Beispiel, Uebung in Jens' Wortwahl), eigenes Allgemeinwissen nur ergaenzend. Pro Beitrag die Quell-Folge in calendar.md notieren. Persoenliches zu Gesundheit/Depression, Tantra, Massage nur mit ausdruecklicher Freigabe von Jens. Keine medizinischen Versprechen. Bei Breathwork: Hinweis "intensive Techniken begleitet, bei gesundheitlichen Fragen aerztlich klaeren". Hypnose: "ersetzt keine Therapie".

## Rhythmus
4 Posts/Woche (ab 22.11.2026): Mo 10:30 Karussell, Mi 10:00 Karussell, Do 18:00 REEL, Fr 10:00 Karussell (Europe/Berlin). Ziel: mehr Reels und Karussells; Reels wachsen Reichweite bei Fremden, Karussells bringen Saves/Shares. Beste Zeiten laut Metricool: Mi/Do/Fr 10:00, Mo 10-11, zweitens ca. 18:00; Wochenende schwach.
Immer mind. 14 Tage Vorlauf als Entwurf in Metricool (Brand 8126656, Instagram, draft:true, instagramData.type POST).

## Post-Ready-Checkliste (jeden Entwurf pruefen)
1. Slide 1: Haken in max. ~10 Woertern (Frage, Mythos, Nutzen, Zahl), lesbar als Thumbnail. Kein Logo-Gedoens.
2. 5-8 Slides, 1 Gedanke pro Slide, max. ~25 Woerter, Text nicht am Rand abgeschnitten (Contact-Sheet ansehen).
3. Vorletzter/letzter Slide: Mehrwert-Zusammenfassung + klarer CTA: Speichern, Teilen ("schick es jemandem, der ..."), Kommentar-Frage, in jedem 2. Post "Folge @jens.lovelifenow fuer mehr".
4. Caption: Zeile 1 = Haken mit Schluesselbegriff (wird in der Vorschau gelesen, auch Suchbegriff), dann 2-4 kurze Absaetze, Kommentarfrage, optionaler Event-Hinweis, am Ende 5-8 passende Hashtags (gemischt gross/klein, kein #fyp-Spam).
5. Kein Kauderwelsch, keine Tippfehler in Hashtags, Umlaute korrekt, Datumsangaben stimmen (Event: Breathwork Session "Weck deine Energie", So 29.11.2026 11:00, Improtheater Mannheim).
6. Alt-Text pro Slide (mediaAltText) mit dem Slide-Text setzen (Barrierefreiheit + Suche).
7. Ersten Kommentar (firstCommentText) fuer zusaetzliche Hashtags/Frage nutzen, wenn sinnvoll.
8. FREIGABE-REGEL (geaendert 22.12.2026): Jens hat ausdruecklich verlangt, dass alles ohne Einzelfreigabe veroeffentlicht wird. Neue Beitraege direkt mit draft:false und autoPublish:true anlegen; bestehende Beitraege bei Optimierung auf draft:false lassen. Vorher galt: Nie draft:false ohne Freigabe.

## Lernschleife
Montags: Metricool-Analytics der letzten 7/30 Tage ziehen (Reichweite, Saves, Shares, Follower-Zuwachs je Post). Gewinner-Hooks/Layouts/Themen in calendar.md unter "Learnings" festhalten und die Planung danach ausrichten (mehr von dem, was gespeichert/geteilt wird).

## Git
Commit-Trailer: `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>` und `Claude-Session: <aktuelle Session-URL>`. Bilder oeffentlich via raw.githubusercontent.com/sandwitcher80/lovelifenowinsta/main/posts/<ordner>/slide_N.png.


## Learnings aus Vorbildern (Screenshots von Jens, 22.11.2026: Accounts @pathionai, @jayantcreates.ai, Anzeige von @albertschulz)
Achtung: Das sind Accounts, die ein Produkt verkaufen; Zahlen (37k Follower, 55 Skills) sind Marketing. Wir uebernehmen nur die Mechaniken. Das Plugin selbst (Ootto claude-content-skills) ist hier nicht installierbar (kein Netz); die Ideen setzen wir selbst um.
1. Hook zuerst, ein Satz, kuehne Aussage + ein Akzentwort in Serif-Kursiv (wie "unlimited reels", "next posts"). Wir nutzen das: pro Headline hoechstens ein kursives Akzentwort.
2. Slide-Dramaturgie: 1 Hook, 2 Problem/Trick, 3 So geht's, 4 Beweis/Beispiel, ..., vorletzter Slide Zusammenfassung, letzter Slide CTA. Kleines Label ueber der Headline (z. B. "DER TRICK") auf jedem Slide.
3. Content-Factory-Ablauf fuer jeden neuen Beitrag: (1) bewaehrtes Format suchen, (2) Format Slide fuer Slide/Frame fuer Frame studieren, (3) 10 Haken schreiben, den besten behalten, (4) in Jens' Stimme skripten, (5) Beat fuer Beat bauen, (6) Caption + Hashtags, (7) Kommentare -> DM-Schleife.
4. Comment-Mining: Fragen aus Jens' Kommentaren/DMs (letzte 30-100) sammeln und daraus naechste Beitraege machen. Dafuer braucht es Jens' eingefuegte Kommentare/DMs (oder Metricool-Inbox, falls vorhanden). Datei: community-fragen.md im Repo (nur Fragen, ohne Namen).
5. Kommentar-Keyword-CTA: In einzelnen Beitraegen "Schreib ATEM in die Kommentare, ich schicke dir die Uebung" (viele Kommentare = starkes Signal). Antwort-DM per Hand oder Automations-Tool von Jens (z. B. ManyChat), nicht ueber Metricool moeglich.
6. Reels ohne Video-KI: Text-/Grafik-Reels per Code gerendert (tools/reel.py), kein Credit-Verbrauch. Hook in den ersten 2 Sekunden, Watch-Through durch Mitmach-Format (z. B. gefuehrte Atemuebung), Ende mit "Speichern fuer spaeter".
7. Content-Multiplikator: 1 Idee -> Karussell + Reel + Zitat-Kachel + Story. Jede Idee mindestens als Karussell UND Reel denken (Reel zeitversetzt 1-2 Wochen spaeter).
8. Titelbild/Cover jedes Reels = Hook als Text, damit das Profilraster einheitlich aussieht.


## Satz-Karussell (Jens, 28.12.2026)
Format nach Vorbild-Screenshot: Cover mit Listenversprechen ("8 Saetze ..."), je Slide ein Satz, Gegensatz-Saetze, Meme-/Humor-Potenzial erlaubt, Teilen-CTA. Layout: `python3 tools/satz.py specs/<name>.json`. Eigene Illustration (Ziege), keine Fremdbilder kopieren. Jens: Content wirkt weichgespuelt, mehr Haltung, Humor, klare Saetze. Alle 2-3 Wochen als Wechsel einsetzen.
