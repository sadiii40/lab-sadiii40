"""
Program: Lab10 Word Count Analyzer
Author: Sadikshya
Purpose: Reads a selected text file and counts how many times each word appears
Date: 2026-03-30
"""

import pathlib
import string

class WordAnalyzer:

    def __init__(self, filepath):
        self.__path = pathlib.Path(filepath)  #store file path
        self.__frequencies = {}         #empty dictionary

    def process_file(self):
        try:
            if not self.__path.exists():    #check if file exists
                raise FileNotFoundError
            
            with self.__path.open('r', encoding='utf-8') as file:
                for line in file:
                    #remove punctuation
                    table = str.maketrans('', '', string.punctuation)
                    line = line.translate(table)
                    line = line.lower()     #make lowercase
                    for word in line.split():
                        self.__frequencies[word] = self.__frequencies.get(word, 0) + 1

            return True         #successful
                
        except FileNotFoundError:
            print("Error: File not found.")     #for missing files
            return False
            
    def print_report(self):
        sorted_words = sorted(self.__frequencies.keys())        #sort alphabetically
        for word in sorted_words:
            print(f"{word:<10} :: {self.__frequencies[word]}")      #print and count

def main():
    #dictionary of file paths
    files = {
        "1": pathlib.Path("princess_mars.txt"),
        "2": pathlib.Path("Tarzan.txt"),
        "3": pathlib.Path("treasure_island.txt"),
        "4": pathlib.Path("monte_cristo.txt")
        }
    
    #for menu display
    labels = {
        "1": "A Princess of Mars (Chapter 1)",
        "2": "Tarzan of the Apes (Chapter 1)",
        "3": "Treasure Island (Chapter 1)",
        "4": "The Count of Monte Cristo (Chapter 1)",
    }

    while True:
        #display menu
        print("\n--- Word Analyzer---")
        print("Please select a file to analyze:")

        for key, label in labels.items():
            print(f" {key}. {label}") #show menu opiton
        print("  5. Exit")              #exit option

        choice = input("\nEnter your choice (1-5): ").strip()   #get user input

        if choice == "5":
            print("\nGoodbye!")     # exit message
            break

        elif choice in files:
            filepath = files[choice]    #get selected file path
            print(f"\nProcessing '{filepath.name}'...") #file being processed
            analyzer = WordAnalyzer(filepath)       #create analyzer object
            if analyzer.process_file():             #process file
                analyzer.print_report()             #print word frequecncy report

        else:
            print("\nInvalid choice. Please select from 1-5.")  #message for invalid input

        input("\nPress Enter to return to the menu...")

if __name__ == "__main__":
    main()   #start