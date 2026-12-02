import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    #Willkommen zum Python Tutorium

    Alle Aufgaben werden hier im Marimo Notebook bearbeitet.

    Manchmal ist dir Code schon vorgegeben, der allerdings mit # auskommentiert ist. Du kannst diesen Code einfach verwenden indem du den # entfernst.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ###Aufgabe 1: Einführung
    - Versuche den Code nachzuvollziehen und führe ihn einmal aus.
    """)
    return


@app.cell
def _():
    #Probiere das System einmal aus, du musst nur die # unten entfernen
    #name = input("Wie heißt du?")
    #modul = input("Was ist dein Lieblingmodul?")
    #alter = input("Wie alt bist du?")
    #print("Hallo " + name)
    #print(f"Dein Lieblingsfach ist {modul}")
    #print("Du bist", alter, "Jahre alt")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
    "🔑 Musterlösung mit Erklärung": mo.md("""
        ### Lösung

        ```python
        name = "Max"
        modul = "Wirtschaftsinformatik"
        alter = 25
        print("Hallo, " + name)
        print(f"Mein Lieblingsfach ist {modul}")
        print("Du bist", alter, "Jahre alt")
        ```

        ### 💡 Erklärung

        - Mit `name = input("Wie heißt du?")` lesen wir die Eingabe des Nutzers ein und speichern diese in der Variable name.
        - `print()` gibt etwas auf dem Bildschirm aus.
        - Mit `print("Hallo", name)` werden der Text und der Inhalt der Variable ausgegeben.
        - Die verschiedenen print-Ausgaben sind gleichwertig, allerdings können mit `+` nur Strings verbunden werden, eine Variable eines anderen Datentyps könnten wir so nicht ausgeben. Die Verknüpfung `,` trennt die Ausgabewerte automatisch durch ein Leerzeichen.""")
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ###Aufgabe 2: Gerade oder Ungerade?
    - Lese eine ganze Zahl ein (input)
    -  kontrolliere ob sie gerade oder ungerade ist und gebe das Ergebnis aus.

    Tipp: Mit dem %-Operator können wir den Rest einer Division bestimmen.
    """)
    return


@app.cell
def _():
    return


@app.cell
def _():
    #Dein Code:

    #???
    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
    "🔑 Musterlösung mit Erklärung": mo.md("""
        ### Lösung

        ```python
        number = int(input("Zahl"))
        if number % 2 == 0:
            print("gerade")
        else:
            print("ungerade")
        ```

        ### 💡 Erklärung

        - input() liefert immer einen String. Wenn du damit rechnen möchtest, musst du ihn in int() oder float() umwandeln.
        - Es wird zuerst die if-Bedingung geprüft, ist diese richtig wird `gerade` ausgegeben, sonst wird der else-Fall ausgeführt.
        - Mit dem `%-Operator` bekommen wir den Rest einer Divison. 
        """)
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ###Aufgabe 3: Taschenrechner
    Mit diesem Code wollen wir einen einfachen Taschenrechner bauen. Ergänze den Code um die fehlenden Operationen.
    - Der Taschenrechner liest zwei Zahlen und einen Operator (+ - * /) ein und gibt das Ergebnis aus.
    - Bei Division durch 0 soll eine Fehlermeldung erscheinen.
    - Wird ein anderer Operator angegeben, soll eine Meldung "Operator unbekannt" kommen.
    """)
    return


@app.cell
def _():
    #Ergänze den Code, entferne zunächst die # unten:
    #zahl1 = int(input("Deine 1.Zahl"))
    #zahl2 = int(input("Deine 2.Zahl"))
    #operator = input("Dein Operator: + - * /")

    #if operator == "+":
    #    print(zahl1+zahl2)
    #???
    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
    "🔑 Musterlösung mit Erklärung": mo.md("""
        ### Lösung

        ```python
        zahl1 = int(input("Deine 1.Zahl"))
        zahl2 = int(input("Deine 2.Zahl"))
        operator = input("Dein Operator: + - * /")

        if operator == "+":
            print(zahl1+zahl2)
        elif operator == "-":
            print(zahl1-zahl2)
        elif operator == "/":
            if zahl2 == 0:
                print("Division durch 0 ist nicht möglich")
            else: 
                print(zahl1/zahl2)
        elif operator == "*":
            print(zahl1*zahl2)
        else:
            print("Operator unbekannt")
        ```

        ### 💡 Erklärung

        - mit `elif (else+if)` erweitern wir unsere Fallunterscheidung um weitere Bedingungen
        - da keine Division durch 0 möglich ist, brauchen wir in diesem Zweig eine weitere Fallunterscheidung
        - sind alle Bedingungen falsch, ist der Operator unbekannt und wir kommen in den else-Zweig
        """)
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ###Aufgabe 4: FizzBuzz
    Gib die Zahlen von 1 bis 100 aus, aber:

    - Ist die Zahl durch 3 teilbar, gib stattdessen Fizz aus.
    - Ist sie durch 5 teilbar, gib Buzz aus.
    - Ist sie durch 3 und 5 teilbar, gib FizzBuzz aus.
    - Sonst gib die Zahl selbst aus.
    """)
    return


@app.cell
def _():
    #Dein Code:

    #???
    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
    "🔑 Musterlösung mit Erklärung": mo.md("""
        ### Lösung

        ```python
        for i in range(1, 101):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)
        ```

        ### 💡 Erklärung

        - `range (1,101)` geht von 1 bis 100, denn das Ende ist exklusiv.
        - Die Reihenfolge: Wir müssen zuerst überprüfen ob die Zahl durch 3 und 5 teilbar ist, würde man zuerst nur auf 3 oder 5 prüfen, ist die Bedingung wahr und die anderen Fallunterscheidungen werden nicht weiter geprüft.
        - Statt `i % 3 == 0 and i % 5 == 0` kannst du auch `i % 15 == 0` schreiben, das ist gleichwertig.
        """)
    })
    return


@app.cell
def _():
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ###Aufgabe 5: Palindrom

    Ein Palindrom ist ein Wort, eine Wortfolge, ein Satz oder auch eine Zahl, die vorwärts wie rückwärts gleich gelesen wird, z. B. „Otto“, „Anna“ oder die Zahl 2442.

    - Wir wollen eine Funktion bauen, die ein Wort entgegennimmt und prüft ob das übergebene Wort ein Palindrom ist.
    - Klein- und Großschreibung ist irrelevant.
    - Gib True zurück wenn das Wort ein Palindrom ist und False wenn es keins ist.
    - Wir wollen das ganze nur auf Wörter beschränken.
    """)
    return


@app.cell
def _():
    # Ergänze den Code, entferne zunächst die # unten:

    def ist_palindrom(wort):
        wort = wort.lower()
        #???

    #eingabe = input("Gib ein Wort ein: ")
    #result = ist_palindrom(eingabe)
    #print(result)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
    "🔑 Musterlösung mit Erklärung": mo.md("""
        ### Lösung

        ```python
        def ist_palindrom(wort):
        wort = wort.lower()
        for i in range(len(wort) // 2):
            if wort[i] != wort[len(wort) - 1 - i]:
                return False
        return True

        eingabe = input("Gib ein Wort ein: ")
        result = ist_palindrom(eingabe)
        print(result)
        ```

        ### 💡 Erklärung

        - mit `def` erstellen wir eine Funktion, der Funktion wird `wort` als Parameter übergeben
        - mit `wort.lower` wird das gesamte Wort kleingeschrieben, so können wir sichergehen, dass Klein- und Großschreibung ignoriert wird.
        - wir iterieren über die Hälfte des Wortes, mit `len(wort)` bekommen wir die Länge des Wortes. Wenn die erste Hälfte stimmt, muss die zweite auch stimmen
        - `wort[i]` greift auf einen Buchstaben von vorne zu,  `wort[len(wort)-1-i]` auf den passenden von hinten
        - `!=` bedeutet ist nicht gleich
        - wird eine Ungleichheit gefunden, gibt die Funktion `False` zurück und wird beendet, finden wir bei der Schleife keine Ungleichheit wird automatisch `True` zurückgegeben
        - wir rufen die Methode über den Methodennamen `ist_palindrom` mit dem gewünschten Wort auf
        """)
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ###Aufgabe 6: Listen

    - Berechne Minimum, Maximum und Durchschnitt der Liste `zahlen` ohne min(), max() und sum().
    - Gib diese mit den `print-Befehlen` aus
    """)
    return


@app.cell
def _():
    #Ergänze den Code:
    zahlen = [4, 8, 15, 16, 23, 42]

    #???

    print("Minimum:",  )
    print("Maximum:", )
    print("Durchschnitt:", )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
    "🔑 Musterlösung mit Erklärung": mo.md("""
        ### Lösung

        ```python
        zahlen = [4, 8, 15, 16, 23, 42]

        minimum = zahlen[0]
        maximum = zahlen[0]
        summe = 0

        for zahl in zahlen:
            if zahl < minimum:
                minimum = zahl
            if zahl > maximum:
                maximum = zahl
            summe += zahl

        durchschnitt = summe / len(zahlen)

        print("Minimum:", minimum)
        print("Maximum:", maximum)
        print("Durchschnitt:", durchschnitt)
        ```

        ### 💡 Erklärung

        - mit `zahlen[0]` greifen wir auf das erste Listenelement zu -> Listen beginnen mit Index 0
        - mit der `for-Schleife` iterieren wir über alle Listenelemente
        - für jedes Listenelement kontrollieren wir ob es kleiner/größer als das aktuelle Minimum/Maximum ist, falls ja aktualisieren wir unsere Variable
        - `summe += zahl` ist äquivalent zu `summe = summe + zahl`
        - um den Durchschnitt zu bestimmen, müssen wir unsere Summe noch durch die Länge der Liste teilen `len(zahlen)`
        """)
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Aufgabe 7: Guessing Game
    Schreibe ein Programm, das eine zufällige Zahl zwischen 1 und 100 erzeugt. Der Nutzer hat maximal 10 Versuche, um die Zahl zu erraten.

    - Lasse den Nutzer in einer Schleife raten, bis die Zahl richtig ist oder 10 Versuche erreicht sind.
    - Gebe nach jedem Tipp aus: `Zu niedrig`, wenn der Tipp kleiner ist als die gesuchte Zahl oder `Zu hoch`, wenn der Tipp größer ist
    - Wenn nach 10 Versuchen nicht richtig geraten wurde: Gebe `Leider verloren` aus und zeigen Sie die gesuchte Zahl.
    - Wenn richtig geraten wurde: Gebe `Gewonnen` und die Anzahl der Versuche aus.

    Hinweis: Es wird angenommen, dass immer ganze Zahlen eingegeben werden.
    """)
    return


@app.cell
def _():
    #Ergänze den Code:

    import random

    gesucht = random.randint(1, 100)

    #???
    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
    "🔑 Musterlösung mit Erklärung": mo.md("""
        ### Lösung

        ```python
        import random

        gesucht = random.randint(1, 100)
        max_versuche = 10
        versuche = 0
        gewonnen = False

        while versuche < max_versuche and not gewonnen:
            tipp = int(input("Dein Tipp (1-100): "))
            versuche += 1

            if tipp < gesucht:
                print("Zu niedrig")
            elif tipp > gesucht:
                print("Zu hoch")
            else:
                gewonnen = True

        if gewonnen:
            print(f"Gewonnen! Du hast {versuche} Versuche gebraucht.")
        else:
            print(f"Leider verloren. Die gesuchte Zahl war {gesucht}.")
        ```

        ### 💡 Erklärung

        - mit `import random` importieren wir das Python-Modul random. Dieses ermöglicht es uns, zufällige Zahlen zu erzeugen.
        - `random.randint(1, 100)` erzeugt eine zufällige ganze Zahl zwischen 1 und 100.
        - `max_versuche = 10`: Der Spieler hat maximal 10 Versuche.
        - `versuche = 0`: Am Anfang hat der Spieler noch keinen Versuch gebraucht.
        - `gewonnen = False`: Am Anfang hat der Spieler noch nicht gewonnen.
        - die `while-Schleife` wird so lange wiederholt, wie die zwei Bedingungen erfüllt sind.
        - `versuche += 1` zählt unsere Versuche und zwar direkt am Anfang der Schleife, damit auch der letzte Versuche gezählt. wird
        """)
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ###Zusatzaufgabe: Tic-Tac-Toe

    Programmiere ein einfaches Tic-Tac-Toe-Spiel für zwei Spieler.

    Spieler X und Spieler O spielen abwechselnd. Ziel ist es, drei gleiche Zeichen in eine waagerechte, senkrechte oder diagonale Reihe zu bringen.

    Das Grundgerüst ist bereits vorhanden. Ergänze die fehlenden Programmteile.

    Spielregeln:
    - Spieler X beginnt.
    - Jeder Spieler wählt ein Feld von 1 bis 9.
    - Ein bereits belegtes Feld darf nicht erneut verwendet werden.
    - Sobald ein Spieler drei Zeichen in einer Reihe hat, gewinnt er.
    - Sind alle Felder belegt, ohne dass jemand gewonnen hat, endet das Spiel unentschieden.

    Das Spielfeld:

    ```
     1 | 2 | 3
    ---+---+---
     4 | 5 | 6
    ---+---+---
     7 | 8 | 9
    ```

    Deine Aufgabe: Ergänze die mit `#???` markierten Stellen im Code.
    """)
    return


app._unparsable_cell(
    r"""
    #Ergänze den Code, zunächst wir dir eine Fehlermeldung angezeigt, wenn du den Code allerdings richtig ergänzt, kannst du ihn ganz normal ausführen:

    #Sollte die Aufgabe zu schwer sein, kannst du dir den Code aus der Musterlösung kopieren, einmal ausprobieren und versuchen nachzuvollziehen, was die verschiedenen Befehle machen

    # Spielfeld wird erzeugt
    feld = [" ", " ", " ",
            " ", " ", " ",
            " ", " ", " "]

    spieler = "X"
    gewinn = False


    # Spielfeld anzeigen
    def spielfeld_anzeigen():
        print()
        print(f" {feld[0]} | {feld[1]} | {feld[2]} ")
        print("---+---+---")
        print(f" {feld[3]} | {feld[4]} | {feld[5]} ")
        print("---+---+---")
        print(f" {feld[6]} | {feld[7]} | {feld[8]} ")
        print()


    # Gewinn überprüfen, Zeile, Reihen oder Diagonale
    def pruefe_gewonnen():

        kombinationen = [
            [0, 1, 2],
            [3, 4, 5],
            [6, 7, 8],
            [0, 3, 6],
            [1, 4, 7],
            [2, 5, 8],
            [0, 4, 8],
            [2, 4, 6]
        ]

        # Durchlaufe alle Gewinnkombinationen
        for k in kombinationen:

            # Prüfe, ob alle drei Felder gleich und nicht leer sind
            if #???:

                return True

        return False


    # Hauptprogramm
    while not gewinn:

        spielfeld_anzeigen()

        print("Spieler", spieler, "ist dran.")

        # Eingabe des Spielers abfragen
        position = #???


        # Prüfe, ob das gewählte Feld frei ist
        if #???:

            # Zeichen des Spielers eintragen
            #???

            # Prüfen, ob der Spieler gewonnen hat
            if #???:
                gewinn = True

            # Prüfen, ob das Spielfeld voll ist
            elif #???:
                break


            # Spieler wechseln
            else:
                if spieler == "X":
                    spieler = "O"
                else:
                    spieler = "X"

        else:
            print("Dieses Feld ist bereits belegt!")


    # Spielergebnis ausgeben
    spielfeld_anzeigen()

    if gewinn:
        print("Spieler", spieler, "hat gewonnen!")
    else:
        print("Unentschieden!")
    """,
    name="_"
)


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
    "🔑 Musterlösung mit Erklärung": mo.md("""
        ### Lösung

        ```python

        # Tic-Tac-Toe

        feld = [" ", " ", " ",
                " ", " ", " ",
                " ", " ", " "]

        spieler = "X"
        gewonnen = False

        def spielfeld_anzeigen():
            print()
            print(f" {feld[0]} | {feld[1]} | {feld[2]} ")
            print("---+---+---")
            print(f" {feld[3]} | {feld[4]} | {feld[5]} ")
            print("---+---+---")
            print(f" {feld[6]} | {feld[7]} | {feld[8]} ")
            print()

        def pruefe_gewonnen():
            kombinationen = [
                [0, 1, 2],
                [3, 4, 5],
                [6, 7, 8],
                [0, 3, 6],
                [1, 4, 7],
                [2, 5, 8],
                [0, 4, 8],
                [2, 4, 6]
            ]

            for k in kombinationen:
                if feld[k[0]] == feld[k[1]] == feld[k[2]] != " ":
                    return True

            return False

        while not gewonnen:
            spielfeld_anzeigen()

            print("Spieler", spieler, "ist dran.")

            position = int(input("Wähle ein Feld (1-9): ")) - 1

            if feld[position] == " ":
                feld[position] = spieler

                if pruefe_gewonnen():
                    gewonnen = True
                elif " " not in feld:
                    break
                else:
                    if spieler == "X":
                        spieler = "O"
                    else:
                        spieler = "X"
            else:
                print("Dieses Feld ist bereits belegt!")

        spielfeld_anzeigen()

        if gewonnen:
            print("Spieler", spieler, "hat gewonnen!")
        else:
            print("Unentschieden!")

        ```

        ### 💡 Erklärung

        ###1. Spielfeld erstellen
        - Das Spielfeld besteht aus 9 Feldern.
        - Jedes Feld enthält zunächst ein Leerzeichen " ".
        - Die Felder werden in einer Liste gespeichert.
        - Die Positionen gehen von 0 bis 8.

        ###2. Variablen festlegen
        - `spieler`: Legt fest, welcher Spieler gerade an der Reihe ist.
        - `gewonnen`: Speichert, ob ein Spieler gewonnen hat.
        - Am Anfang beginnt Spieler X

        ###3. Spielfeld anzeigen
        - `def spielfeld_anzeigen():` Erstellt eine Funktion, die das Spielfeld auf dem Bildschirm ausgibt.
        - Die Zahlen in der Liste werden als 3x3-Spielfeld dargestellt.
        - Mit print() werden die Trennlinien und Zeichen ausgegeben.

        ###4. Gewinn überprüfen
        - `def pruefe_gewonnen():` Diese Funktion überprüft, ob ein Spieler gewonnen hat.
        - Dafür gibt es 8 mögliche Gewinnkombinationen: 3 waagerechte Reihen, 3 senkrechte Reihen, 2 diagonale Reihen -> diese stecken alle in k
        - `if feld[k[0]] == feld[k[1]] == feld[k[2]] != " ":` Überprüft, ob drei Felder das gleiche Zeichen enthalten.
        - Die Felder dürfen nicht leer sein.

        ###5. Hauptschleife des Spiels
        - `while not gewonnen:` Die Schleife wiederholt das Spiel, solange noch niemand gewonnen hat.
        - Zuerst wird das Spielfeld angezeigt.
        - Danach wird ausgegeben, welcher Spieler an der Reihe ist.

        ###6. Eingabe der Spieler
        - `position = int(input("Wähle ein Feld (1-9): ")) - 1` Der Spieler wählt eine Position zwischen 1 und 9.
        - `- 1` wandelt die Position in den passenden Listenindex (0 bis 8) um.

        ###7. Prüfen, ob ein Feld frei ist
        - `if feld[position] == " ": feld[position] = spieler` 
        - Überprüft, ob das ausgewählte Feld leer ist.
        - Wenn es frei ist, wird dort das Zeichen des aktuellen Spielers eingetragen.
        - Ist es bereits belegt, erscheint eine Fehlermeldung.

        ###8. Gewinn oder Unentschieden prüfen
        - `if pruefe_gewonnen():` Zuerst wird überprüft, ob jemand gewonnen hat
        - `elif " " not in feld:` Wenn kein Feld mehr frei ist und niemand gewonnen hat, endet das Spiel mit einem Unentschieden.
        - `break` beendet die Schleife sofort.

        ###9. Spieler wechseln
        - Wenn X gespielt hat, ist O an der Reihe.
        - Wenn O gespielt hat, ist X an der Reihe.

        ###10. Spielergebnis ausgeben
        - Am Ende wird das Spielfeld noch einmal angezeigt.
        - Danach wird ausgegeben, ob ein Spieler gewonnen hat oder ob es unentschieden steht.
        """)
    })
    return


if __name__ == "__main__":
    app.run()
