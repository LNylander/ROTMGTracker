# Created by Lei
# Date created: 06/25/2026
# Date last edited: 06/26/2026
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
finally:
    if (connection):
        cursor.close()
        connection.close()
        print("PostgreSQL connection is closed")

class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("CHARACTER SELECT")
        self.newCharImage = PhotoImage(file="C:\\Users\\leigh\\ROTMGTracker\\Assets\\CharacterImages\\newChar.png")

        label = tk.Label(self, text="CHARACTER SELECT")
        label.pack()

        button = tk.Button(self, image=self.newCharImage)
        button.pack()


if __name__ == "__main__":
    app = App()
    app.mainloop()