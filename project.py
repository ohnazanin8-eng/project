from graphics import *
import csv
STATIONS = {
    "LJ": ["LJ1", "LJ2"],
    "TJ": ["TJ1", "TJ2"],
    "HJ": ["HJ1", "HJ2"],
    "PV": ["PV1"],
    "100m": ["Track"],
    "200m": ["Track"],
    "400m": ["Track"],
    "800m": ["Track"],
    "1600m": ["Track"]
}
stages = ['LJ', "TJ", 'HJ', 'PV', '100', '200', '400', '800', '1600'] #Lista med grenarna i tävlingen
filename = "athletes.csv" #Ger filnamnet till variabeln filename

def read_file(): #funktion för att läsa fil
    infile = open(filename, "r") #öppnar filen i läsläge

    headerLine= infile.readline().strip()  #läser in första raden i filen (headern)
    header = headerLine.split(",")  #delar upp headern i en lista


    for line in infile:  #loopar igenom varje rad i filen
            
            #Första kolumnen är namn för atleten
        athlete_name = data[0]  #hämtar namnet på atleten från första kolumnen
        athlete_name = athlete_name.strip()  #tar bort eventuella extra mellanslag runt namnet
        athlete_data = {}  #skapar en tom ordbok för atleten

        for i in range (1, len(header)): #Här går vi igenom varje kolumn där vi tidigare har splitat upp varje del med kommatecken
            event = header[i]  #hämtar namnet på grenen från headern
            result = data[i].strip()  #hämtar resultatet för grenen och tar bort eventuella extra mellanslag
            athlete_data[event] = result  #lägger till resultatet i ordboken med grenen som nyckel



        data = infile.readline()  #läser upp all data i filen
        print(data)           # Läser upp och skriver ut all data i filen
        infile.close()

read_file()