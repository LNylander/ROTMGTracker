# Created by Lei
# Date created: 06/25/2026
# Date last edited: 07/11/2026
#
# To Do:
# - Paths only work for my specific computer. Figure out how to make them universal? Not a priority, but it would be nice.
# - Use psycopg2 to query table, for every character in there make a button/image

import tkinter as tk
from tkinter import PhotoImage
import psycopg2
from psycopg2 import Error

try:
    connection = psycopg2.connect(user="postgres",
                                  password="root",
                                  host="localhost",
                                  port="5432",
                                  database="rotmgCharacters")
    cursor = connection.cursor()
    print("PostgreSQL server information")
    print(connection.get_dsn_parameters(), "\n")
    cursor.execute("SELECT version();")
    record = cursor.fetchone()
    print("You are connected to - ", record, "\n")
except (Exception, Error) as error:
    print("Error while connecting to PostgreSQL", error)

classes = ["archer", "assassin", "bard", "druid", "huntress", "kensei",
           "knight", "mystic", "necromancer", "ninja", "paladin", "priest",
           "rogue", "samurai", "sorcerer", "summoner", "trickster", "warrior", "wizard"]

class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("CHARACTER SELECT")
        self.newCharImage = PhotoImage(file="C:\\Users\\leigh\\ROTMGTracker\\Assets\\CharacterImages\\newChar.png")
        self.archerImage = PhotoImage(file="C:\\Users\\leigh\\ROTMGTracker\\Assets\\CharacterImages\\archer.png")
        self.assassinImage = PhotoImage(file="C:\\Users\\leigh\\ROTMGTracker\\Assets\\CharacterImages\\assassin.png")
        self.bardImage = PhotoImage(file="C:\\Users\\leigh\\ROTMGTracker\\Assets\\CharacterImages\\bard.png")
        self.druidImage = PhotoImage(file="C:\\Users\\leigh\\ROTMGTracker\\Assets\\CharacterImages\\druid.png")
        self.huntressImage = PhotoImage(file="C:\\Users\\leigh\\ROTMGTracker\\Assets\\CharacterImages\\huntress.png")
        self.kenseiImage = PhotoImage(file="C:\\Users\\leigh\\ROTMGTracker\\Assets\\CharacterImages\\kensei.png")
        self.knightImage = PhotoImage(file="C:\\Users\\leigh\\ROTMGTracker\\Assets\\CharacterImages\\knight.png")
        self.mysticImage = PhotoImage(file="C:\\Users\\leigh\\ROTMGTracker\\Assets\\CharacterImages\\mystic.png")
        self.necromancerImage = PhotoImage(file="C:\\Users\\leigh\\ROTMGTracker\\Assets\\CharacterImages\\necromancer.png")
        self.ninjaImage = PhotoImage(file="C:\\Users\\leigh\\ROTMGTracker\\Assets\\CharacterImages\\ninja.png")
        self.paladinImage = PhotoImage(file="C:\\Users\\leigh\\ROTMGTracker\\Assets\\CharacterImages\\paladin.png")
        self.priestImage = PhotoImage(file="C:\\Users\\leigh\\ROTMGTracker\\Assets\\CharacterImages\\priest.png")
        self.rogueImage = PhotoImage(file="C:\\Users\\leigh\\ROTMGTracker\\Assets\\CharacterImages\\rogue.png")
        self.samuraiImage = PhotoImage(file="C:\\Users\\leigh\\ROTMGTracker\\Assets\\CharacterImages\\samurai.png")
        self.sorcererImage = PhotoImage(file="C:\\Users\\leigh\\ROTMGTracker\\Assets\\CharacterImages\\sorcerer.png")
        self.summonerImage = PhotoImage(file="C:\\Users\\leigh\\ROTMGTracker\\Assets\\CharacterImages\\summoner.png")
        self.tricksterImage = PhotoImage(file="C:\\Users\\leigh\\ROTMGTracker\\Assets\\CharacterImages\\trickster.png")
        self.warriorImage = PhotoImage(file="C:\\Users\\leigh\\ROTMGTracker\\Assets\\CharacterImages\\warrior.png")
        self.wizardImage = PhotoImage(file="C:\\Users\\leigh\\ROTMGTracker\\Assets\\CharacterImages\\wizard.png")

        label = tk.Label(self, text="CHARACTER SELECT")
        label.pack()

        button = tk.Button(self, image=self.newCharImage)
        button.pack()

    def on_closing(self):
        if (connection):
            cursor.close()
            connection.close()
            print("PostgreSQL connection is closed")
        app.destroy()

    def find_characters(self):
        cursor.execute("SELECT * FROM characters")
        character = cursor.fetchone()
        
        while (character):
            if (character[1] == classes[0]):
                button = tk.Button(self, image=self.archerImage)
            elif (character[1] == classes[1]):
                button = tk.Button(self, image=self.assassinImage)
            elif (character[1] == classes[2]):
                button = tk.Button(self, image=self.bardImage)
            elif (character[1] == classes[3]):
                button = tk.Button(self, image=self.druidImage)
            elif (character[1] == classes[4]):
                button = tk.Button(self, image=self.huntressImage)
            elif (character[1] == classes[5]):
                button = tk.Button(self, image=self.kenseiImage)
            elif (character[1] == classes[6]):
                button = tk.Button(self, image=self.knightImage)
            elif (character[1] == classes[7]):
                button = tk.Button(self, image=self.mysticImage)
            elif (character[1] == classes[8]):
                button = tk.Button(self, image=self.necromancerImage)
            elif (character[1] == classes[9]):
                button = tk.Button(self, image=self.ninjaImage)
            elif (character[1] == classes[10]):
                button = tk.Button(self, image=self.paladinImage)
            elif (character[1] == classes[11]):
                button = tk.Button(self, image=self.priestImage)
            elif (character[1] == classes[12]):
                button = tk.Button(self, image=self.rogueImage)
            elif (character[1] == classes[13]):
                button = tk.Button(self, image=self.samuraiImage)
            elif (character[1] == classes[14]):
                button = tk.Button(self, image=self.sorcererImage)
            elif (character[1] == classes[15]):
                button = tk.Button(self, image=self.summonerImage)
            elif (character[1] == classes[16]):
                button = tk.Button(self, image=self.tricksterImage)
            elif (character[1] == classes[17]):
                button = tk.Button(self, image=self.warriorImage)
            elif (character[1] == classes[18]):
                button = tk.Button(self, image=self.wizardImage)
            button.pack()
            character = cursor.fetchone()


if __name__ == "__main__":
    app = App()
    app.protocol("WM_DELETE_WINDOW", app.on_closing)
    app.find_characters()
    app.mainloop()
