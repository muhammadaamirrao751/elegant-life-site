"""Extra FAQ questions and keyword phrases for calculators, chosen from Google autocomplete suggestions (15 Dec 2026).

Autocomplete shows what people type; it does not give search volume. Every answer below matches what the page's own
calculator does (checked against pipeline/toolbox.py). load() in calcguides.py merges these into the main guides:
new keywords go after the existing ones and new questions go after the existing questions, skipping repeats.
Answers may hold simple inline HTML such as links.
"""

EXTRA = {
    "mortgage-calculator": {
        "kws": ["mortgage payment calculator", "how to calculate mortgage payment", "mortgage calculator with extra payments", "monthly mortgage payment formula"],
        "faq": [
            ("How do I calculate a mortgage payment by hand?",
             "Use M = P × r × (1 + r)^n ÷ ((1 + r)^n − 1). P is the loan (price minus deposit), r is the monthly rate (the yearly rate divided by 12, as a decimal) and n is the number of months. In a spreadsheet the PMT function does the same sum. This calculator gives the same result without the algebra."),
            ("Can I add extra repayments?",
             "Not on this page. To see how much interest and time an extra amount each month saves, use the <a href=\"extra-repayment-calculator.html\">extra repayment calculator</a>."),
            ("How much mortgage can I afford?",
             "Try different home prices and deposits until the monthly repayment fits your budget with room to spare. Lenders decide using your income, debts and their own rules, so this is a starting point only. The <a href=\"debt-to-income-calculator.html\">debt-to-income calculator</a> shows your repayments as a share of income."),
        ],
    },
    "loan-calculator": {
        "kws": ["loan calculator with extra payments", "monthly loan payment calculator", "loan payment formula", "loan calculator with interest"],
        "faq": [
            ("Can I use this for a car, personal or home loan?",
             "Yes, for any loan with a fixed rate and equal monthly payments. For a car with a deposit, trade-in and sales tax, try the <a href=\"auto-loan-calculator.html\">auto loan calculator</a>. For a home, try the <a href=\"mortgage-calculator.html\">mortgage calculator</a>."),
            ("How is the monthly payment worked out?",
             "Payment = L × r ÷ (1 − (1 + r)^−n), where L is the loan amount, r is the monthly rate (yearly rate ÷ 12, as a decimal) and n is the number of months."),
            ("Can I see each payment split into interest and principal?",
             "The <a href=\"amortization-calculator.html\">amortization calculator</a> shows the balance year by year. To test extra payments, use the <a href=\"extra-repayment-calculator.html\">extra repayment calculator</a>."),
        ],
    },
    "compound-interest-calculator": {
        "kws": ["compound interest calculator monthly", "compound interest calculator with monthly contributions", "compound interest calculator with inflation"],
        "faq": [
            ("Can I add monthly contributions?",
             "Not on this page, which starts from one amount. To add a fixed amount every month, use the <a href=\"investment-calculator.html\">investment calculator</a>."),
            ("How do I allow for inflation?",
             "This result is not adjusted for inflation. Run the <a href=\"inflation-calculator.html\">inflation calculator</a> with the same years to see what the total could be worth in today's money."),
            ("Can I use it for a 401(k) or retirement account?",
             "It shows how a lump sum grows at a steady rate, so it can give a rough idea for any account where interest or returns compound. It does not include contribution limits, employer matching, fees or tax. The <a href=\"retirement-calculator.html\">retirement calculator</a> adds monthly savings."),
        ],
    },
    "age-calculator": {
        "kws": ["age calculator by date of birth", "age calculator in months", "age calculator from date to date", "age calculator formula"],
        "faq": [
            ("How do I find my age in months?",
             "The result shows years, months and days. For total months, multiply the years by 12 and add the months. The result also shows your total days."),
            ("How do I find the time between two dates?",
             "Use the second box to pick the end date instead of today. For plain days, weeks and weekdays between two dates, try the <a href=\"date-calculator.html\">date calculator</a>."),
            ("What is the age calculator formula?",
             "Count whole years from the birth date, then whole months, then the days left over. The calculator does this for you and also shows the days until your next birthday."),
        ],
    },
    "percentage-calculator": {
        "kws": ["percentage calculator between two numbers", "percentage difference calculator", "percentage calculator for grades", "percentage formula"],
        "faq": [
            ("How do I work out the percentage difference between two numbers?",
             "The page shows the percentage change from Number A to Number B: (B − A) ÷ A × 100. If neither number is the starting point, the usual percentage difference is |A − B| ÷ ((A + B) ÷ 2) × 100."),
            ("How do I turn a test score into a percentage?",
             "Put your score in Number A and the total marks in Number B, then read the line that says A is this share of B. For example, 45 out of 60 is 75%."),
            ("What is the basic percentage formula?",
             "Part ÷ whole × 100 = percentage. To find a percentage of a number, multiply the number by the percentage and divide by 100."),
        ],
    },
    "tdee-calculator": {
        "kws": ["tdee calculator accurate", "tdee formula", "how to calculate tdee", "maintenance calories calculator for women"],
        "faq": [
            ("What formula does this TDEE calculator use?",
             "It works out BMR with the Mifflin-St Jeor equation: 10 × weight (kg) + 6.25 × height (cm) − 5 × age, then +5 for men or −161 for women. It then multiplies by an activity factor: 1.2, 1.375, 1.55, 1.725 or 1.9."),
            ("How accurate is a TDEE calculator?",
             "It is an estimate. Two people with the same numbers can burn different amounts of energy. Use the result as a starting point, watch your weight over a few weeks and adjust."),
            ("Can I use it while pregnant or breastfeeding?",
             "No. It is for adults who are not pregnant or breastfeeding, because energy needs change in those times. Ask a doctor, midwife or dietitian."),
        ],
    },
    "date-calculator": {
        "kws": ["days between two dates calculator", "date calculator add days", "date calculator between two dates", "count days between dates"],
        "faq": [
            ("Is the end date counted?",
             "No. The days between are counted from the start date up to, but not including, the end date. Add 1 if you want both dates counted."),
            ("How do I subtract days from a date?",
             "Type a minus sign in the days box, for example -30, to get the date 30 days before the start date."),
            ("Does it count public holidays?",
             "No. The weekday count is Monday to Friday only and does not allow for public holidays."),
        ],
    },
    "gpa-calculator": {
        "kws": ["gpa calculator from percentage", "cumulative gpa calculator", "college gpa calculator", "high school gpa calculator"],
        "faq": [
            ("How do I find my cumulative GPA?",
             "Cumulative GPA = (old GPA × old credits + new grade points) ÷ total credits. Enter your new courses here to get the new grade points (GPA × credits), then add them to your earlier total."),
            ("Can I enter percentages?",
             "No. The box takes letter grades such as A, B+ or C- and the credits. Convert a percentage to a letter using your school's grade table first."),
            ("Is a college GPA worked out differently from a high school GPA?",
             "The sum is the same: points times credits, divided by total credits. Schools may use different point values, weights for honours courses or different credit systems, so check your own school's rules."),
        ],
    },
    "tip-calculator": {
        "kws": ["tip calculator restaurant", "tip calculator split bill", "how to calculate a 20 percent tip"],
        "faq": [
            ("How do I calculate a 20% tip in my head?",
             "Move the decimal point one place left to get 10%, then double it. On a bill of 80, 10% is 8, so 20% is 16."),
            ("How do I split a bill with tip?",
             "Type the bill, the tip percentage and the number of people. The calculator adds the tip and divides the total, showing what each person pays and the tip per person."),
        ],
    },
    "retirement-calculator": {
        "kws": ["retirement calculator by age", "retirement savings calculator", "how much will I have at retirement"],
        "faq": [
            ("How much will I have at 65?",
             "Enter your age, set Retire at age to 65, then add what you have saved, what you add each month and the return you expect. The result shows the balance at 65 and a monthly income spread over your retirement years."),
            ("Does it include inflation and tax?",
             "No. Neither is included, so treat the balance as a pre-tax figure that may buy less in future. Run the amount through the <a href=\"inflation-calculator.html\">inflation calculator</a> for a rough view."),
        ],
    },
    "salary-calculator": {
        "kws": ["salary calculator hourly", "hourly to salary calculator", "annual salary to hourly calculator", "pay calculator before tax"],
        "faq": [
            ("Does it work out take-home pay for my state?",
             "No. It converts pay between hourly, weekly, monthly and yearly before tax and does not use state or country rules. For tax from brackets you enter, try the <a href=\"income-tax-calculator.html\">income tax calculator</a>."),
            ("How do I convert a yearly salary to an hourly rate?",
             "Divide the yearly salary by 52 weeks, then by your hours a week. For example, 52,000 a year at 40 hours a week is 25 an hour before tax."),
        ],
    },
    "due-date-calculator": {
        "kws": ["due date calculator by conception date", "due date calculator based on last period", "due date calculator from ovulation", "due date calculator week by week"],
        "faq": [
            ("Can I use my ovulation date?",
             "Conception usually happens within about a day of ovulation, so you can choose the conception method and enter your ovulation date. To estimate ovulation, use the <a href=\"ovulation-calculator.html\">ovulation calculator</a>."),
            ("What if my cycle is not 28 days?",
             "The last-period method adds 280 days and assumes a 28-day cycle. If your cycle is longer or shorter, or you know the conception date, the date can differ. A midwife or doctor can confirm it with a scan. The <a href=\"pregnancy-calculator.html\">pregnancy calculator</a> lets you enter your cycle length."),
            ("How is a due date worked out from conception?",
             "This calculator adds 266 days to the conception date. For a frozen or fresh embryo transfer it adds 263 days for a day 3 transfer and 261 days for a day 5 transfer."),
        ],
    },
    "macro-calculator": {
        "kws": ["macro calculator for weight loss", "how to calculate macros", "macros percentage to grams"],
        "faq": [
            ("How do I turn a percentage split into grams?",
             "Protein grams = calories × protein share ÷ 4. Carb grams = calories × carb share ÷ 4. Fat grams = calories × fat share ÷ 9. The calculator does this for you."),
            ("How do I find my calories first?",
             "Use the <a href=\"tdee-calculator.html\">TDEE calculator</a> for an estimate of the calories you use in a day, then enter your own target here. This tool does not set a weight-loss or muscle-gain target for you."),
        ],
    },
    "concrete-calculator": {
        "kws": ["concrete calculator yards", "concrete calculator for slab", "how many bags of concrete do I need", "concrete volume formula"],
        "faq": [
            ("How do I convert cubic metres to cubic yards?",
             "Multiply cubic metres by 1.308. For example, 2 cubic metres is about 2.6 cubic yards. To use feet, divide feet by 3.281 to get metres first."),
            ("How do I work out the cost of concrete?",
             "Take the volume from the calculator, including your spare, and multiply by your supplier's price per cubic metre. For bags, multiply the number of bags by the price of one bag."),
        ],
    },
    "discount-calculator": {
        "kws": ["discount calculator with tax", "sale price calculator", "discount formula", "percent off calculator"],
        "faq": [
            ("What is the discount formula?",
             "Sale price = original price × (1 − discount ÷ 100). The amount you save is original price × discount ÷ 100."),
            ("How do I add sales tax after a discount?",
             "Work out the sale price here first, then add tax with the <a href=\"sales-tax-calculator.html\">sales tax calculator</a>. Tax is normally charged on the reduced price, but check the shop's receipt."),
        ],
    },
    "bmi-calculator": {
        "kws": ["BMI calculator women", "BMI calculator men", "BMI calculator for teens", "BMI calculator by age and gender"],
        "faq": [
            ("Is BMI different for men and women?",
             "For adults the formula and the usual ranges are the same: weight in kg divided by height in metres squared. Body shape and muscle differ between people, so BMI alone does not describe health."),
            ("Can I use it for children and teens?",
             "No. For children and teens, BMI is read against growth charts for their age and sex, not the adult ranges. Ask a doctor or nurse."),
        ],
    },
}
