# 💰 Expense Manager (Python + CSV)

A simple and practical **Expense Tracking CLI Application** built using Python and CSV for persistent storage.  
This tool helps users record daily spending, categorize expenses, and analyze monthly totals — making it useful for budgeting and personal finance tracking.

---

## 🚀 Features

- Add Expense with Date, Category, Description & Amount
- View all saved expenses in formatted output
- Search expenses by category with total categorized cost
- Monthly summary: total spending within a specific month
- Data stored permanently in `expenses.csv` (no delete or overwrite)
- CLI user interface using modern `match–case` syntax
- Auto-generate CSV file with header if missing

---

## 🧠 Skills & Concepts Learned

| Concept | Description |
|--------|-------------|
| CSV Handling | `csv.DictWriter`, `csv.DictReader`, append & read operations |
| File Handling | File creation, existence check, header management |
| Date/Time Processing | `datetime.strptime()` and `strftime()` formatting |
| CLI Menu System | Menu-driven control flow |
| Conditional Filtering | Category-based and month-based querying |
| Data Aggregation | Summation logic for totals |

---

## 📂 Project Structure
```bash
Expense-Manager-CSV/
│── main.py
│── expenses.csv
│── README.md
```

---

## 📌 Requirements

- Python 3.10+
- Required modules: (already built-in)
  - `csv`
  - `datetime`
  - `os`

---

## ▶️ How to Run

```bash
python main.py
```

---

## 📸 Example Output
```bash
===== Expense Manager =====

1. Add Expense
2. View All Expenses
3. Search By Category
4. Monthly Summary
5. Exit

Enter choice: 1
Enter date (DD-MM-YYYY) : 12-01-2025
Enter category : Food
Enter description : Pizza
Enter amount : 250

✅ Expense Added Successfully!

=== Expenses By Food ===
Date: 12-01-2025
Expense: Food | Pizza
Amount: 250

Categorized Total Expenses : 250
```

---

## Screen Shots 
![output](/images/1.png)
![output](/images/2.png)
![output](/images/3.png)
![output](/images/4.png)
![output](/images/5.png)
![output](/images/6.png)

---

## 🔧 Future Enhancements
- Table format display using tabulate
- Export report to Excel using openpyxl
- Monthly chart summary using Matplotlib
- GUI version with Tkinter / CustomTkinter
- Cloud sync & authentication
- Convert to REST API using Flask / FastAPI

---

## ⭐ Author
- Tejas Kapse
- Python Developer | Automation | Tech Enthusiast
- 🔗 LinkedIn: https://www.linkedin.com/in/tejas-kapse/
- 🔗 GitHub: https://github.com/tejaskapse1902

---