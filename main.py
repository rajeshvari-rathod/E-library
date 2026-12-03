import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

class elibrary:
    def __init__(self,data_book=None,data_issues=None):
          self.data_book = data_book
          self.data_issues = data_issues

    def add_book(self):
         try:
            print("=" * 10)
            print("*** Add book ***")
            print("=" * 10)

            title = input("Enter your book title").lower()
            author = input("Enter your author")
            gen = input("Enter your gen book")
            quantity = int(input("Enter your quantity of book"))

            new_book = {"title":title,"author":author,"gen":gen,"quantity":quantity}

            self.data_book = pd.cocant([self.data_book, self.dataframe([new_book])],ignore_index=True)
            self.data_book.to_csv("book.csv",Index = False)
            print("Add book succeffully")
            print(self.data_book.tail(1)) 

         except:
              print("Enter your valid number")

    def  update_inv(self):
         try:
            print("=" * 10)
            print("*** update book ***")
            print("=" * 10)

            title = input("Enter your book name").lower()
            quantity = int(input("Enter your new quantity"))

            if title in self.data_book["title"].values:
                 self.data_book.loc[self.data_book["title"]==title,["quantity"]==quantity]
                 self.data_book.to_csv("book.csv",Index = False)
                 print("Book quantity update succeffully")
            else:
                 print("invalid number")
         except:
              print("Enter your valid number")

    def issues_book(self):
         try:
              print("=" * 10)
              print("*** issues book")
              print("=" * 10)

              title = input("Enter your book name").lower()
              member = input("Enter your childer name")
              quantity = int(input("Enter your number of book"))
              date = input("Enter your book issues date (YYYY-MM-DD)")

              new_issues = {"title":title,"member":member,"quantity":quantity,"date":date}

              self.data_book = pd.cocant([self.data_book, self.dataframe([new_issues])],ignore_index=True)
              self.data_book.loc[self.data_book["title"]==title,["quantity"]==quantity]
              self.data_book.to_csv("book.csv",Index = False)
              print("issues_book  update succfully")

         except:
              print("Enter your valid number")

    def  generate_report(self):
         try:
              print("=" * 10)
              print("*** generate_report ***")
              print("=" * 10)

              print("1. Book avalibale by gener")
              print("2. Book avalibale by author")
              print("3. Monthy book issues")
              print("4. Book issues by gener")
              print("5. Book quantity heatmap")
              print("6. back to main menu")

              choice = int(input("Enter your number (1-6)"))

              data = pd.merge(self.data_issues, self.data_book, on="title")


              if choice == 1:
                   gener_book = self.data_book.groupby("gener")["quantity"].sum().reset_index()
                   sns.barplot(x=gener_book, y=gener_book.values)
                   plt.title("Book avalibale by gener")
                   plt.xlabel("gener")
                   plt.ylabel("Book avalibale")
                   plt.show()

              elif choice == 2:
                    author_book = self.data_book.groupby("author")["quantity"].sum().reset_index()

                    sns.barplot(x=author_book, y=author_book.values)
                    plt.title("Book avalibale by author")
                    plt.xlabel("author")
                    plt.ylabel("Book avalibale")
                    plt.xticks(rotation=45)
                    plt.show()

              elif choice == 3:
                    data["date"] = pd.to_datetime(data["date"])
                    data["month"] = data["date"].dt.to_period("M").astype(str)

                    monthly_issues = data.groupby("month")["quantity_issues"].sum().reset_index()

                    plt.plot(monthly_issues, monthly_issues.values, marker="o")
                    plt.title("Book monthly issues")
                    plt.xlabel("month")
                    plt.ylabel("Book issues")
                    plt.show()

              elif choice == 4:
                   gener_issues = data.groupby("gener")["quantity_issues"].sum().reset_index()

                   plt.pie(gener_issues.values,labels=gener_issues,autopct="%1.1f%%")
                   plt.title("Book gener_issues")
                   plt.show()

              elif choice == 5:
                    book_issues = data.groupby("title")["quantity_issues"].sum().reset_index()

                    book_quantity = self.data_book[["title", "quantity"]]
                    heatmap_data = pd.merge(book_quantity, book_issues ,on="title")
                    
                    correlation = heatmap_data[["quantity", "quantity_issues"]].corr()
                    sns.heatmap(correlation, annot=True, camp="coolwarm")
                    plt.title("Book quantity_issues")
                    plt.show()

              elif choice == 6:      
                     print("Invalid number")

         except:
              print("Enter your valid number")

    def library_analysis(self):
         try:
              while True:
               print("=" * 10)
               print("*** library_analysis ***")
               print("=" * 10)

               print("1. total book avalibale")
               print("2. total book issues")
               print("3. most issues book")
               print("4 book with lowest issues")
               print("5. back to main menu")

               choice = int(input("Enter your number (1-5)"))

               if choice == 1:
                    total_books = self.data_books["quantity"].sum()
                    print("total books available :", total_books)

               elif choice == 2:
                    total_issued = self.data_issues["quantity_issues"].sum()
                    print("total books issues :", total_issued)

               elif choice == 3:
                    top_books = self.data_issues.groupby("title")["quantity_issues"].sum().sort_values(ascending=False)
                    print(top_books)

               elif choice == 4:
                    low_books = self.data_issues.groupby("title")["quantity_issues"].sum().sort_values()

                    print("book with lowest issues :")
                    if len(low_books) > 0:
                        print(low_books.idxmin())

               elif choice == 5:
                    break
               else:
                    print("Invalid number")
         except:
              print("Enter your valid number")

    def load_data(self):
         try:
           while True:
                print("=" * 10)
                print("*** library_analysis ***")
                print("=" * 10)

                print("1. load data set") 
                print("2. Check Missing Values")
                print("3. Fill Missing Values With 0")
                print("4. Drop Rows With Missing Values")
                print("5. First 5 Rows")
                print("6. Data Info")
                print("7. Back To Main Menu")

                choice = int(input("Enter your number : "))

                if choice == 1:
                    self.data_books = pd.read_csv("books.csv")
                    self.data_issues = pd.read_csv("issues.csv")
                    print("DataSets Loaded Successfully !!")

                elif choice == 2:
                    print("Books Missing Values")
                    print(self.data_books.isna().sum())

                    print("Issues Missing Values")
                    print(self.data_issues.isna().sum())

                elif choice == 3:
                    self.data_books = self.data_books.fillna(0)
                    self.data_issues = self.data_issues.fillna(0)
                    print("Missing Values Filled Successfully !!")

                elif choice == 4:
                    self.data_books = self.data_books.dropna()
                    self.data_issues = self.data_issues.dropna()
                    print("Missing Rows Removed Successfully !!")

                elif choice == 5:
                    print(self.data_books.head())
                    print(self.data_issues.head())

                elif choice == 6:
                    self.data_books.info()
                    self.data_issues.info()

                elif choice == 7:
                    break
                else:
                    print("Invalid number")

                if choice in [3, 4]:
                    self.data_books.to_csv("books.csv", index=False)
                    self.data_issues.to_csv("issues.csv", index=False)
         except:
              print("Enter your valid number")

    def main_menu(self):
         while True:
              print("*********** E-Library **********")
              print("1. Data_loding and data_cleaning")
              print("2. Add new book")
              print("3. Update book")
              print("4. issues book")
              print("5. generate report with data_visualiztaion")
              print("6. Library analysis")
              print("7. Exit")

              choice = int(input("Enter your Number (1-7)"))

              if choice == 1:
                   self. load_data()

              elif choice == 2:
                   self. add_book() 

              elif choice == 3:
                   self.update_inv()

              elif choice == 4:
                   self.issues_book()

              elif choice == 5:
                   self.generate_report()

              elif choice == 6:
                   self.library_analysis()

              elif choice == 7:
                   print("Invalid Number")
                   break
              else:
                   print("Enter your valid number")

if __name__ == "__ main __":
     obj = elibrary()
     obj.main_menu()                   


                  

        