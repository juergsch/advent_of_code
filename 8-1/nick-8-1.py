class Auswertung():

    def __init__(self):
        self.resultat = 0#Ergebnis Auswertung
        self.Fehlercode = 0#Um mögliche Fehler darzustellen
        self.__abstaende = []#Variable für die Abstände der Junction Boxen
        self.__verbindungen = []#Für die Netze
        self.eingang = []#Input
        self.__positionen = []  # Junction Boxen (Koordinaten)


    def __Aufteilen(self):#Funktion für die Auswertung der Zeilen
        for x in range(len(self.__positionen)):
            for y in range(len(self.__positionen)):
                try:
                    abstand = (self.__positionen[y]['X'] - self.__positionen[x]['X'])**2 + (self.__positionen[y]['Y'] - self.__positionen[x]['Y'])**2 + (self.__positionen[y]['Z'] - self.__positionen[x]['Z'])**2
                    if(x != y) and (x < y):
                        self.__abstaende.append([abstand,x,y])

                except IndexError:
                    print("Index war out of range")
                    self.Fehlercode += 1
                except:
                    print("Error")

        self.__abstaende.sort()



    def __Verbinden(self):

        limit = min(1000, len(self.__abstaende))#Limit für die 1000 kurzesten Abstände
        for x in range(limit):
            a = self.__abstaende[x][1]#Indexe der kürzesten Abstände
            b = self.__abstaende[x][2]

            if(b > a):#Damit a immer der tiefere ist
                kurz = a
                a = b
                b = kurz

            a_index = -1#Um abzuspeichern, welchen Ort das a in --verbindungen hat
            b_index = -1

            for y in range(len(self.__verbindungen)):#Stellewird überprüft ob schon vorhanden in __verbindungen
                if(self.__verbindungen[y][0] == a):
                    a_index = y

                if(self.__verbindungen[y][0] == b):
                    b_index = y

            if(a_index == -1):#Falls a oder b noch nicht vorhanden in __verbindungen
                self.__verbindungen.append([a,1])
                a_index = len(self.__verbindungen)-1

            if(b_index == -1):
                self.__verbindungen.append([b,1])
                b_index = len(self.__verbindungen)-1

            if (b_index != -1 ) and b_index != a_index:#Um die Verbindungen zusammenzufügen
                self.__verbindungen[a_index][1] += self.__verbindungen[b_index][1]
                self.__verbindungen.pop(b_index)

            for z in range(1001):#1000 kürzeste Abstände nur ersetzten für schnelleres Programm
                if(self.__abstaende[z][1]) == b:
                    self.__abstaende[z][1] = a
                if(self.__abstaende[z][2]) == b:
                    self.__abstaende[z][2] = a

                # if(z == 1000):

                #     print("Berechnen")

        self.__verbindungen.sort()

    def __Beenden(self):
        self.__verbindungen = sorted(
            self.__verbindungen, key=lambda x: x[1], reverse=True
        )

        if len(self.__verbindungen) < 3:
            print("Zu wenig Verbindungen für Resultat")
            self.Fehlercode += 1
            return

        self.resultat = (
                self.__verbindungen[0][1]
                * self.__verbindungen[1][1]
                * self.__verbindungen[2][1]
        )

    #Funktion um die Auswertung

    def Start_Auswertung(self,eingang):#Es wird der Funktion der Input des Benutzers übergeben
        for x in range(len(eingang)):
            try:
                werte  = eingang[x].split(',')
                zeile = {'X' : int(werte[0]), 'Y' : int(werte[1]),'Z' : int(werte[2])}
                self.__positionen.append(zeile)

            except ValueError:
                self.Fehlercode += 1
                print("Es gab einen Value Error --> Wahrscheinlich schlechter Input")

            except Exception as e:
                self.Fehlercode += 1
                print("ERROR")

        self.__Aufteilen()

        self.__Verbinden()

        self.__Beenden()

#Main
if __name__ == '__main__':
    # eingang = []
    # while True:#Input einlesen
    #     try:
    #
    #         line = input()
    #
    #     except EOFError:
    #         break
    #
    #     eingang.append(line)

    with open("8-1/junction_boxes_coordinates.txt", "r") as file:
        eingang = file.read().split("\n")



    Objekt1 = Auswertung()#Objekt erstellen
    Objekt1.Start_Auswertung(eingang)

    if(Objekt1.Fehlercode >= 1):
        print(f"Es gab {Objekt1.Fehlercode} Fehler/n")

    print(f"Das Resultat ist: {Objekt1.resultat}")#Resultat auf Konsole schreiben