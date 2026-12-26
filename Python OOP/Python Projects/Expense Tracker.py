class Expence:
    def __init__(self, iid, title, amount, category, date):
        self.id = iid
        self.title = title 
        self.amount = amount
        self.category = category
        self.date =  date

    def display(self):
        print(f"id = {self.id} ")
        print(f"title = {self.title} ")
        print(f"amount = {self.amount} ")
        print(f"category = {self.category} ")
        print(f"date = {self.date} ")
        
       
# class ExpenseManager:
#     def __init__(self):
#         self.expenses  = []

    # def updating_expences(self, add, view, update, delete):
    #         self.add_expense() = add
    #         self.view_expenses() = view
    #         self.update_expense() = update
    #         self.delete_expense() = delete
        
    
obj = Expence(1, 'rice', 5000, 'karyana', '10-2-2026')
obj.display()
