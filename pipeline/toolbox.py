"""Single-purpose calculators: /calculators/<slug>.html. All maths runs in the browser (assets/toolbox.js).

One entry per calculator: slug, name, search description (110-155 characters), what it does,
how it is worked out, fields, and the body of a JavaScript function that gets the field
values `v` and returns rows of [label, result] (first row is the headline).
"""
import html, json, os

import guides, calcguides

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def n(i, label, value):
    return (i, label, "number", value)


def d(i, label, value=""):
    return (i, label, "date", value)


def t(i, label, value):
    return (i, label, "text", value)


def s(i, label, *options):
    return (i, label, "select", options)


def a(i, label, value):
    return (i, label, "area", value)


def c(i, label, value=True):
    return (i, label, "check", value)


SEX = s("sex", "Sex", ("f", "Female"), ("m", "Male"))
UNIT = s("units", "Units", ("m", "cm / kg"), ("i", "feet / pounds"))
# Fields that change with the unit switch (assets/toolbox.js converts them back to metric).
MEASURE = {"h": "height", "w": "weight", "neck": "length", "waist": "length", "hip": "length"}
SWITCHED = ("body-fat-calculator", "bmr-calculator", "ideal-weight-calculator", "tdee-calculator",
            "protein-calculator", "calories-burned-calculator")

MONEY = [
    ("mortgage-calculator", "Mortgage Calculator",
     "Free mortgage calculator: enter the price, deposit, interest rate and years to see the monthly repayment and the total interest you would pay.",
     "Estimate the monthly repayment on a home loan.",
     "The loan is the price minus your deposit. It uses the standard repayment formula with interest charged monthly. Fees, taxes and insurance are not included.",
     [n("price", "Home price", 600000), n("dep", "Deposit", 120000), n("rate", "Interest rate (% a year)", 6), n("years", "Loan term (years)", 30)],
     "if(v.dep>v.price)return [['Check your numbers','The deposit cannot be more than the price']];var L=v.price-v.dep,m=v.years*12,p=pmt(L,v.rate/1200,m);return [['Monthly repayment',money(p)],['Loan amount',money(L)],['Total interest',money(p*m-L)],['Total paid on the loan',money(p*m)]]"),
    ("loan-calculator", "Loan Calculator",
     "Free loan calculator: see the monthly payment, total interest and total cost of a personal loan from the amount, rate and number of months.",
     "Work out the payments on any fixed-rate loan.",
     "Each month you pay the same amount. Part covers the interest on what you still owe and the rest reduces the loan. Fees are not included.",
     [n("amt", "Loan amount", 20000), n("rate", "Interest rate (% a year)", 9), n("m", "Months", 60)],
     "var p=pmt(v.amt,v.rate/1200,v.m);return [['Monthly payment',money(p)],['Total interest',money(p*v.m-v.amt)],['Total paid',money(p*v.m)]]"),
    ("auto-loan-calculator", "Auto Loan Calculator",
     "Free car loan calculator: add the car price, deposit, trade-in, tax and rate to estimate your monthly car payment and the total interest.",
     "Estimate the monthly payment on a car.",
     "Sales tax is added to the price, then your deposit and trade-in are taken off. The rest is repaid in equal monthly payments. Registration and insurance are not included.",
     [n("price", "Car price", 35000), n("down", "Deposit", 5000), n("trade", "Trade-in value", 0), n("tax", "Sales tax (%)", 0), n("rate", "Interest rate (% a year)", 8), n("m", "Months", 60)],
     "if(v.down+v.trade>v.price*(1+v.tax/100))return [['Check your numbers','Deposit and trade-in are more than the car costs']];var L=v.price*(1+v.tax/100)-v.down-v.trade,p=pmt(L,v.rate/1200,v.m);return [['Monthly payment',money(p)],['Amount borrowed',money(L)],['Total interest',money(p*v.m-L)]]"),
    ("interest-calculator", "Interest Calculator",
     "Free simple interest calculator: enter the amount, yearly rate and time to see the interest earned or charged and the final total.",
     "Work out simple interest.",
     "Simple interest = amount × rate × years. Interest is not added back to the amount. For interest on interest, use the compound interest calculator.",
     [n("p", "Amount", 10000), n("rate", "Interest rate (% a year)", 5), n("years", "Years", 3)],
     "var i=v.p*v.rate/100*v.years;return [['Interest',money(i)],['Total',money(v.p+i)]]"),
    ("payment-calculator", "Payment Calculator",
     "Free payment calculator: find how long it takes to clear a debt with a fixed monthly payment, and how much interest you pay along the way.",
     "How long will it take to pay off a balance?",
     "Each month interest is added to the balance and your payment is taken off. If the payment is not more than the monthly interest, the debt never ends.",
     [n("amt", "Balance owed", 8000), n("rate", "Interest rate (% a year)", 18), n("pay", "Monthly payment", 250)],
     "var r=v.rate/1200;if(v.pay<=v.amt*r)return [['This payment is too small','It does not cover the monthly interest of '+money(v.amt*r)]];var b=v.amt,m=0,paid=0;while(b>0.005&&m<2400){var x=Math.min(v.pay,b*(1+r));b=b*(1+r)-x;paid+=x;m++}return [['Time to pay off',Math.floor(m/12)+' years '+m%12+' months'],['Total interest',money(paid-v.amt)],['Total paid',money(paid)]]"),
    ("retirement-calculator", "Retirement Calculator",
     "Free retirement calculator: project your savings at retirement from what you have now, your monthly contributions and an assumed return.",
     "See what your savings could grow to by retirement.",
     "Savings grow monthly at the return you choose. The monthly income figure spreads the balance over your years in retirement at the same return. Returns are never certain, and tax and inflation are not included.",
     [n("age", "Your age", 30), n("ret", "Retire at age", 65), n("have", "Saved so far", 20000), n("add", "Added each month", 500), n("rate", "Return (% a year)", 6), n("last", "Years in retirement", 25)],
     "var r=v.rate/1200,m=(v.ret-v.age)*12;if(m<=0)return [['Check your ages','Retirement age must be higher than your age']];var f=grow(v.have,v.add,r,m);return [['Savings at retirement',money(f)],['You put in',money(v.have+v.add*m)],['Monthly income for '+v.last+' years',money(pmt(f,r,v.last*12))]]"),
    ("amortization-calculator", "Amortization Calculator",
     "Free amortization calculator: see a year-by-year schedule of how each loan payment splits into interest and principal until it is paid off.",
     "See your loan balance year by year.",
     "Early payments are mostly interest. Later payments reduce more of the balance. The schedule assumes a fixed rate and no extra payments.",
     [n("amt", "Loan amount", 300000), n("rate", "Interest rate (% a year)", 6), n("years", "Years", 25)],
     "var r=v.rate/1200,m=Math.round(v.years*12),p=pmt(v.amt,r,m),b=v.amt,rows=[['Monthly payment',money(p)]],yi=0,yp=0;for(var k=1;k<=m&&k<=1200;k++){var i=b*r;yi+=i;yp+=p-i;b-=p-i;if(k%12==0||k==m){rows.push(['Year '+Math.ceil(k/12),'Principal '+money(yp)+' · Interest '+money(yi)+' · Left '+money(Math.max(b,0))]);yi=yp=0}}return rows"),
    ("investment-calculator", "Investment Calculator",
     "Free investment calculator: estimate the future value of a starting sum plus monthly additions at the yearly return you choose.",
     "Estimate how an investment could grow.",
     "Returns are added monthly. Real investments go up and down, and fees and tax reduce the result.",
     [n("have", "Starting amount", 5000), n("add", "Added each month", 300), n("rate", "Return (% a year)", 7), n("years", "Years", 15)],
     "var m=v.years*12,f=grow(v.have,v.add,v.rate/1200,m),put=v.have+v.add*m;return [['Future value',money(f)],['You put in',money(put)],['Growth',money(f-put)]]"),
    ("inflation-calculator", "Inflation Calculator",
     "Free inflation calculator: see what something could cost in future and what today's money would be worth at the inflation rate you choose.",
     "See how rising prices change the value of money.",
     "You choose the average yearly inflation rate. This tool does not use official price data, so check your national statistics office for past rates.",
     [n("amt", "Amount today", 1000), n("rate", "Inflation (% a year)", 3), n("years", "Years", 10)],
     "var f=Math.pow(1+v.rate/100,v.years);return [['Cost in the future',money(v.amt*f)],['Buying power of this amount then',money(v.amt/f)]]"),
    ("finance-calculator", "Finance Calculator",
     "Free time value of money calculator: find the future value from a present value, regular payment, rate per period and number of periods.",
     "A time value of money tool for future value.",
     "The present value grows at the rate for each period, and each payment is added at the end of its period.",
     [n("pv", "Present value", 1000), n("pay", "Payment each period", 100), n("rate", "Rate per period (%)", 0.5), n("k", "Number of periods", 120)],
     "var f=grow(v.pv,v.pay,v.rate/100,v.k);return [['Future value',money(f)],['Total payments',money(v.pay*v.k)],['Interest',money(f-v.pv-v.pay*v.k)]]"),
    ("income-tax-calculator", "Income Tax Calculator",
     "Free income tax calculator: enter your own tax brackets to see the tax, take-home income, average rate and top rate for any country.",
     "Work out tax from the brackets of your country.",
     "Tax rules change and differ between countries, so type in the current brackets from your tax office. Each line is the income where a rate starts, then the rate. The brackets filled in are only an example. Levies, credits and deductions are not included.",
     [n("inc", "Yearly taxable income", 70000), a("br", "Brackets: starts at, rate %", "0 0\n20000 15\n50000 30\n120000 40")],
     "if(lines(v.br).some(function(x){return x.length<2||!(+x[0]>=0)||!(+x[1]>=0&&+x[1]<=100)}))return [['Check your brackets','Each line needs a starting income and a rate from 0 to 100']];var b=lines(v.br).map(function(x){return x.map(Number)}).sort(function(x,y){return x[0]-y[0]}),tax=0,top=0;b.forEach(function(x,i){var end=b[i+1]?b[i+1][0]:Infinity;if(v.inc>x[0]){tax+=(Math.min(v.inc,end)-x[0])*x[1]/100;top=x[1]}});return [['Tax',money(tax)],['Income after tax',money(v.inc-tax)],['Average rate',num(v.inc?tax/v.inc*100:0)+'%'],['Top rate reached',top+'%']]"),
    ("compound-interest-calculator", "Compound Interest Calculator",
     "Free compound interest calculator: see how savings grow when interest is added yearly, quarterly, monthly or daily over the years.",
     "See interest earning interest.",
     "Total = amount × (1 + rate ÷ n) raised to n × years, where n is how often interest is added each year.",
     [n("p", "Starting amount", 10000), n("rate", "Interest rate (% a year)", 5), n("years", "Years", 10), s("k", "Interest added", ("12", "Monthly"), ("1", "Yearly"), ("4", "Quarterly"), ("365", "Daily"))],
     "var k=+v.k,f=v.p*Math.pow(1+v.rate/100/k,k*v.years);return [['Total',money(f)],['Interest earned',money(f-v.p)],['Effective yearly rate',num((Math.pow(1+v.rate/100/k,k)-1)*100)+'%']]"),
    ("salary-calculator", "Salary Calculator",
     "Free salary converter: turn an hourly, weekly, monthly or yearly wage into every other pay period using your own hours and days.",
     "Convert pay between hourly, weekly, monthly and yearly.",
     "It uses 52 weeks a year and 12 months a year, before tax. Unpaid leave is not taken off.",
     [n("amt", "Pay", 30), s("per", "Per", ("h", "Hour"), ("d", "Day"), ("w", "Week"), ("f", "Fortnight"), ("m", "Month"), ("y", "Year")), n("hw", "Hours a week", 38), n("dw", "Days a week", 5)],
     "var y={h:v.amt*v.hw*52,d:v.amt*v.dw*52,w:v.amt*52,f:v.amt*26,m:v.amt*12,y:v.amt}[v.per];return [['Yearly',money(y)],['Monthly',money(y/12)],['Fortnightly',money(y/26)],['Weekly',money(y/52)],['Daily',money(y/52/v.dw)],['Hourly',money(y/52/v.hw)]]"),
    ("interest-rate-calculator", "Interest Rate Calculator",
     "Free interest rate calculator: find the yearly rate hidden in a loan from the amount borrowed, the monthly payment and the term.",
     "Find the rate you are really paying.",
     "The tool tries rates until the monthly payment matches yours. Fees paid separately are not counted.",
     [n("amt", "Amount borrowed", 20000), n("pay", "Monthly payment", 415), n("m", "Months", 60)],
     "if(v.pay*v.m<v.amt)return [['Check your numbers','The payments add up to less than the amount borrowed']];var lo=0,hi=1;for(var i=0;i<100;i++){var mid=(lo+hi)/2;if(pmt(v.amt,mid,v.m)>v.pay)hi=mid;else lo=mid}return [['Interest rate a year',num(lo*1200)+'%'],['Total interest',money(v.pay*v.m-v.amt)]]"),
    ("sales-tax-calculator", "Sales Tax Calculator",
     "Free sales tax and GST calculator: add tax to a price or remove it from a tax-inclusive price using any rate, such as 10% GST or VAT.",
     "Add or remove sales tax, GST or VAT.",
     "To add tax, multiply the price by 1 plus the rate. To remove it, divide by 1 plus the rate. Use the rate that applies where you live.",
     [n("p", "Price", 100), n("rate", "Tax rate (%)", 10), s("mode", "The price", ("add", "Does not include tax"), ("rem", "Already includes tax"))],
     "var net=v.mode=='add'?v.p:v.p/(1+v.rate/100),tax=net*v.rate/100;return [['Price with tax',money(net+tax)],['Price without tax',money(net)],['Tax',money(tax)]]"),
    ("discount-calculator", "Discount Calculator",
     "Free discount calculator: enter the price and percent off to see the sale price and how much you save, with an optional second discount.",
     "Find the sale price after a percent off.",
     "The first discount comes off the price. A second discount, if you add one, comes off the already reduced price, so 20% then 10% is 28% off, not 30%.",
     [n("p", "Original price", 80), n("off", "Discount (%)", 25), n("off2", "Extra discount (%)", 0)],
     "if(v.off<0||v.off>100||v.off2<0||v.off2>100)return [['Check your numbers','A discount is between 0 and 100']];var f=v.p*(1-v.off/100)*(1-v.off2/100);return [['Sale price',money(f)],['You save',money(v.p-f)],['Total discount',num(v.p?(1-f/v.p)*100:0)+'%']]"),
    ("tip-calculator", "Tip Calculator",
     "Free tip calculator: enter the bill, tip percentage and number of people to see the tip, the total and what each person should pay.",
     "Work out a tip and split the bill.",
     "Tip = bill × tip percentage. The total is divided equally between the people you enter. Tipping customs differ between countries.",
     [n("bill", "Bill amount", 90), n("pc", "Tip (%)", 10), n("who", "People", 3)],
     "if(v.who<1||v.who%1)return [['Check your numbers','People must be a whole number, 1 or more']];var t=v.bill*v.pc/100;return [['Each person pays',money((v.bill+t)/v.who)],['Tip',money(t)],['Total with tip',money(v.bill+t)],['Tip per person',money(t/v.who)]]"),
    ("savings-calculator", "Savings Calculator",
     "Free savings goal calculator: enter your goal, current savings, interest rate and years to see how much to save each month to get there.",
     "How much to save each month to reach a goal.",
     "Your current savings grow monthly at the rate you choose. The tool then finds the equal monthly amount, added at the end of each month, that fills the gap. Tax and fees are not included.",
     [n("goal", "Savings goal", 20000), n("have", "Saved so far", 2000), n("rate", "Interest rate (% a year)", 4), n("years", "Years to reach it", 3)],
     "var m=Math.round(v.years*12),r=v.rate/1200;if(m<1)return [['Check your numbers','Allow at least one month']];var f=Math.pow(1+r,m),gap=v.goal-v.have*f;if(gap<=0)return [['Save each month',money(0)],['Note','Your current savings already reach the goal']];var p=r?gap*r/(f-1):gap/m;return [['Save each month',money(p)],['Months',num(m,0)],['You add in total',money(p*m)],['Interest earned',money(v.goal-v.have-p*m)]]"),
    ("credit-card-payoff-calculator", "Credit Card Payoff Calculator",
     "Free credit card payoff calculator: enter your balance, interest rate and target months to see the monthly payment that clears the card.",
     "The monthly payment that clears a card in time.",
     "It treats the balance as a fixed loan with interest charged monthly and no new purchases. Card companies often charge interest daily, so your statement can differ a little.",
     [n("bal", "Card balance", 3000), n("rate", "Interest rate (% a year)", 20), n("m", "Pay it off in (months)", 12)],
     "if(v.m<1||v.m%1)return [['Check your numbers','Months must be a whole number, 1 or more']];var p=pmt(v.bal,v.rate/1200,v.m);return [['Monthly payment',money(p)],['Total interest',money(p*v.m-v.bal)],['Total paid',money(p*v.m)]]"),
    ("down-payment-calculator", "Down Payment Calculator",
     "Free down payment calculator: see the deposit, loan amount and upfront cash needed from a home price, down payment percentage and costs.",
     "Deposit and upfront cash for a home.",
     "Down payment = price × percentage. The loan is the rest of the price. Buying costs are your own estimate as a percentage of the price; they vary a lot by place.",
     [n("price", "Home price", 500000), n("pc", "Down payment (%)", 20), n("cost", "Buying costs (% of price)", 3)],
     "if(v.pc<0||v.pc>100)return [['Check your numbers','The down payment is between 0 and 100 percent']];var d=v.price*v.pc/100,c=v.price*v.cost/100;return [['Cash needed upfront',money(d+c)],['Down payment',money(d)],['Buying costs',money(c)],['Loan amount',money(v.price-d)]]"),
    ("roi-calculator", "ROI Calculator",
     "Free ROI calculator: enter what you paid, what it is worth now and the years held to see the gain, return on investment and yearly rate.",
     "Return on investment, total and per year.",
     "ROI = (final value − cost) ÷ cost. The yearly figure is the steady rate that would turn the cost into the final value over the years you enter.",
     [n("cost", "Amount invested", 10000), n("end", "Final value", 13000), n("years", "Years held", 3)],
     "if(v.cost<=0||v.end<0)return [['Check your numbers','The amount invested must be more than zero']];var rows=[['Return on investment',num((v.end-v.cost)/v.cost*100)+'%'],['Gain or loss',money(v.end-v.cost)]];if(v.years>0)rows.push(['Yearly rate (compound)',num((Math.pow(v.end/v.cost,1/v.years)-1)*100)+'%']);return rows"),
    ("margin-calculator", "Margin Calculator",
     "Free profit margin calculator: enter cost and selling price to see the profit, profit margin and markup percentage for a product or job.",
     "Profit margin and markup from cost and price.",
     "Profit = price − cost. Margin is profit as a share of the selling price. Markup is profit as a share of the cost.",
     [n("cost", "Cost", 60), n("price", "Selling price", 100)],
     "if(v.price<=0||v.cost<0)return [['Check your numbers','The selling price must be more than zero']];var g=v.price-v.cost,rows=[['Profit margin',num(g/v.price*100)+'%'],['Profit',money(g)]];if(v.cost>0)rows.push(['Markup',num(g/v.cost*100)+'%']);return rows"),
    ("gst-calculator", "GST Calculator",
     "Free GST calculator for Australia: add 10% GST to a price or take it out of a GST-inclusive price, and see the GST amount.",
     "Add or remove Australian GST.",
     "To add GST, multiply by 1.1. To find the GST inside a price that includes it, divide by 11. The rate box starts at Australia's 10% and you can change it.",
     [n("p", "Price", 100), s("mode", "What to do", ("add", "Add GST"), ("rem", "Remove GST")), n("rate", "GST rate (%)", 10)],
     "var add=v.mode=='add',net=add?v.p:v.p/(1+v.rate/100),gross=add?v.p*(1+v.rate/100):v.p;return [['GST',money(gross-net)],[add?'Price with GST':'Price without GST',money(add?gross:net)]]"),
    ("break-even-calculator", "Break Even Calculator",
     "Free break even calculator: enter fixed costs, selling price and cost per unit to see how many sales you need before you make a profit.",
     "Sales needed to cover your costs.",
     "Each sale contributes price minus variable cost towards fixed costs. Units to break even = fixed costs ÷ that amount, rounded up.",
     [n("fixed", "Fixed costs", 5000), n("price", "Selling price per unit", 50), n("var", "Variable cost per unit", 30)],
     "var m=v.price-v['var'];if(m<=0)return [['Check your numbers','The price must be higher than the cost per unit']];var k=Math.ceil(v.fixed/m-1e-9);return [['Units to break even',num(k,0)],['Sales needed',money(k*v.price)],['Earned per sale',money(m)]]"),
    ("extra-repayment-calculator", "Extra Repayment Calculator",
     "Free extra repayment calculator: see how much sooner your loan is paid off and how much interest you save by paying extra each month.",
     "What extra repayments save you.",
     "The loan is worked through month by month: interest is added, then your normal repayment plus the extra is taken off. Fees and rate changes are not included.",
     [n("amt", "Loan amount", 400000), n("rate", "Interest rate (% a year)", 6), n("years", "Loan term (years)", 30), n("extra", "Extra each month", 200)],
     "var r=v.rate/1200,M=v.years*12,p=pmt(v.amt,r,M),b=v.amt,k=0,I=0;while(b>0.005&&k<M){var i=b*r;I+=i;b=Math.max(0,b+i-p-v.extra);k++}return [['New payoff time',Math.floor(k/12)+' years '+k%12+' months'],['Interest saved',money(p*M-v.amt-I)],['Normal monthly repayment',money(p)],['Total interest with extra',money(I)]]"),
    ("mortgage-payoff-calculator", "Mortgage Payoff Calculator",
     "Free mortgage payoff calculator: enter your balance, rate and a target number of years to find the monthly repayment that clears the loan.",
     "The repayment needed to pay off your loan by a date you choose.",
     "It works out the fixed monthly repayment that brings the balance to zero in your target time, then compares it with what you pay now.",
     [n("bal", "Loan balance now", 350000), n("rate", "Interest rate (% a year)", 6), n("pay", "What you pay each month now", 2200), n("years", "Pay it off in (years)", 15)],
     "var k=Math.round(v.years*12),p=pmt(v.bal,v.rate/1200,k);return [['Repayment needed',money(p)],['Extra each month',money(Math.max(0,p-v.pay))],['Total interest at that pace',money(p*k-v.bal)]]"),
    ("refinance-calculator", "Refinance Calculator",
     "Free refinance calculator: compare your current loan rate with a new one to see the monthly saving and how long it takes to recover the fees.",
     "Is switching loans worth it?",
     "Both repayments are worked out on the same balance and time left. Months to recover the fees = fees ÷ monthly saving, rounded up.",
     [n("bal", "Loan balance", 400000), n("years", "Years left", 25), n("old", "Current rate (% a year)", 6.5), n("new", "New rate (% a year)", 5.9), n("fees", "Cost of switching", 1500)],
     "var k=Math.round(v.years*12),a=pmt(v.bal,v.old/1200,k),b=pmt(v.bal,v['new']/1200,k),save=a-b;if(save<=0)return [['Check your numbers','The new rate does not lower the repayment']];return [['Monthly saving',money(save)],['Months to recover fees',String(Math.ceil(v.fees/save-1e-9))],['New monthly repayment',money(b)],['Net saving over the loan',money(save*k-v.fees)]]"),
    ("debt-payoff-calculator", "Debt Payoff Calculator",
     "Free debt payoff calculator: list your debts to compare the snowball and avalanche methods and see when you could be debt free.",
     "A payoff plan for several debts.",
     "Every debt gets its minimum payment each month. Spare money goes to one target debt: the smallest balance (snowball) or the highest rate (avalanche). When a debt clears, its payment moves to the next.",
     [a("x", "One debt per line: name, balance, rate %, minimum payment", "Card 3000 19.9 90\nCar 9000 8 300\nPersonal 5000 12 160"), n("extra", "Extra you can pay each month", 200), s("how", "Method", ("snow", "Snowball: smallest balance first"), ("ava", "Avalanche: highest rate first"))],
     "var rows=lines(v.x),D=[];for(var j=0;j<rows.length;j++){var q=rows[j],z=q.length,d={name:q.slice(0,z-3).join(' '),b:+q[z-3],r:+q[z-2]/1200,min:+q[z-1]};if(z<4||!(d.b>0)||!(d.r>=0&&d.r<1)||!(d.min>=0))return [['Check your list','Each line needs a name, balance, rate and minimum payment']];D.push(d)}if(!D.length||D.length>50)return [['Check your list','Enter 1 to 50 debts']];D.sort(function(p,q){return v.how=='ava'?q.r-p.r||p.b-q.b:p.b-q.b||q.r-p.r});var budget=D.reduce(function(t,d){return t+d.min},v.extra),m=0,I=0,first='';while(D.some(function(d){return d.b>0.005})){if(++m>1200)return [['Check your numbers','These payments do not clear the debts']];var left=budget;D.forEach(function(d){if(d.b<=0.005)return;var i=d.b*d.r;I+=i;d.b+=i;var x=Math.min(d.min,d.b,left);d.b-=x;left-=x});D.forEach(function(d){if(d.b<=0.005||left<=0)return;var x=Math.min(d.b,left);d.b-=x;left-=x});if(!first)D.some(function(d){if(d.b<=0.005){first=d.name;return true}return false})}return [['Debt free in',Math.floor(m/12)+' years '+m%12+' months'],['Paid off first',first],['Total interest',money(I)],['Paid each month',money(budget)]]"),
    ("budget-calculator", "Budget Calculator",
     "Free budget calculator: enter your monthly income and spending to see what is left over and what share of your income you keep.",
     "What is left after your monthly costs.",
     "Left over = income minus all spending. The share left is that amount divided by income.",
     [n("inc", "Monthly income after tax", 5000), n("home", "Rent or mortgage", 1800), n("food", "Food", 700), n("car", "Transport", 350), n("bills", "Bills and insurance", 450), n("other", "Everything else", 500)],
     "var out=v.home+v.food+v.car+v.bills+v.other,left=v.inc-out;return [['Left over',money(left)],['Share of income left',num(left/v.inc*100,1)+'%'],['Total spending',money(out)],['Housing share',num(v.home/v.inc*100,1)+'%']]"),
    ("freelance-rate-calculator", "Freelance Rate Calculator",
     "Free freelance rate calculator: turn the yearly income you want, your costs and your billable hours into the hourly rate you need to charge.",
     "The hourly rate that covers your goal.",
     "Rate = (income you want + yearly costs) ÷ (working weeks × billable hours a week). Tax and super come out of the income figure.",
     [n("pay", "Yearly income you want (before tax)", 80000), n("cost", "Yearly business costs", 10000), n("off", "Weeks off a year", 6), n("hrs", "Billable hours a week", 25)],
     "var h=(52-v.off)*v.hrs,r=(v.pay+v.cost)/h;return [['Hourly rate needed',money(r)],['Billable hours a year',num(h,0)],['Day rate (8 hours)',money(r*8)]]"),
]

HEALTH = [
    ("bmi-calculator", "BMI Calculator",
     "Free BMI calculator for adults: enter height and weight to see your body mass index and the healthy weight range for your height.",
     "Body mass index for adults.",
     "BMI = weight in kilograms ÷ height in metres squared. It is a rough screening number: it does not separate muscle from fat and is not meant for children or during pregnancy.",
     [n("h", "Height (cm)", 170), n("w", "Weight (kg)", 68)],
     "var m=v.h/100,b=v.w/m/m;return [['Your BMI',num(b)],['Adult category',b<18.5?'Underweight':b<25?'Healthy range':b<30?'Overweight':'Obesity range'],['Healthy weight for your height',num(18.5*m*m)+' to '+num(24.9*m*m)+' kg']]"),
    ("body-fat-calculator", "Body Fat Calculator",
     "Free body fat calculator using the US Navy tape measure method: enter height, neck, waist and hip measurements to get an estimate.",
     "Estimate body fat with a tape measure.",
     "This is the US Navy circumference method. Measure the waist at the navel for men and at the narrowest point for women. It can be several percent out either way.",
     [UNIT, SEX, n("h", "Height (cm)", 170), n("neck", "Neck (cm)", 34), n("waist", "Waist (cm)", 75), n("hip", "Hip (cm, women)", 98)],
     "var L=Math.log10,x=v.sex=='m'?495/(1.0324-.19077*L(v.waist-v.neck)+.15456*L(v.h))-450:495/(1.29579-.35004*L(v.waist+v.hip-v.neck)+.221*L(v.h))-450;if((v.sex=='m'?v.waist-v.neck:v.waist+v.hip-v.neck)<=0||!(x>=2&&x<=75))return [['Check your measurements','These do not give a believable result']];return [['Estimated body fat',num(x)+'%']]"),
    ("bmr-calculator", "BMR Calculator",
     "Free BMR calculator: estimate the energy your body uses at rest with the Mifflin-St Jeor formula, in calories and kilojoules a day.",
     "Basal metabolic rate: energy used at rest.",
     "Mifflin-St Jeor: 10 × weight + 6.25 × height − 5 × age, then +5 for men or −161 for women. It is an estimate for adults.",
     [UNIT, SEX, n("age", "Age", 30), n("h", "Height (cm)", 170), n("w", "Weight (kg)", 68)],
     "var b=10*v.w+6.25*v.h-5*v.age+(v.sex=='m'?5:-161);return [['BMR',num(b,0)+' kcal a day'],['In kilojoules',num(b*4.184,0)+' kJ a day'],['Lightly active day (about)',num(b*1.375,0)+' kcal']]"),
    ("ideal-weight-calculator", "Ideal Weight Calculator",
     "Free ideal weight calculator: compare common height-based formulas with the healthy BMI weight range for adults, shown in kilograms.",
     "Compare common ideal weight formulas.",
     "The Devine and Robinson formulas were made for medical dosing, not as goals. A healthy weight is a range and depends on your build.",
     [UNIT, SEX, n("h", "Height (cm)", 170)],
     "var o=Math.max(v.h/2.54-60,0),m=v.sex=='m',x=v.h/100;return [['Healthy BMI range',wt(18.5*x*x,24.9*x*x)],['Devine formula',wt((m?50:45.5)+2.3*o)],['Robinson formula',wt((m?52:49)+(m?1.9:1.7)*o)]]"),
    ("pace-calculator", "Pace Calculator",
     "Free running pace calculator: enter distance and finish time to get your pace per kilometre and per mile, plus your average speed.",
     "Running and walking pace from distance and time.",
     "Pace is total time divided by distance. One mile is 1.609344 kilometres.",
     [n("km", "Distance (km)", 5), n("h", "Hours", 0), n("mi", "Minutes", 30), n("sec", "Seconds", 0)],
     "var s=v.h*3600+v.mi*60+v.sec,p=s/v.km;if(s<=0)return [['Check your numbers','Enter a finish time']];return [['Pace per km',hms(p)],['Pace per mile',hms(p*1.609344)],['Speed',num(v.km/s*3600)+' km/h']]"),
    ("pregnancy-calculator", "Pregnancy Calculator",
     "Free pregnancy week calculator: from the first day of your last period, see how many weeks along you may be and your estimated due date.",
     "How many weeks pregnant could you be?",
     "It counts 280 days from the first day of the last period and adjusts for your cycle length. A scan and your midwife or doctor give better dates.",
     [d("lmp", "First day of last period"), n("cyc", "Cycle length (days)", 28)],
     "if(isNaN(v.lmp))return [['Pick a date','Choose the first day of your last period']];var due=v.lmp+(280+v.cyc-28)*DAY,g=Math.floor((today()-(due-280*DAY))/DAY);if(g<0||g>301)return [['Estimated due date',date(due)]];return [['You may be',Math.floor(g/7)+' weeks '+g%7+' days'],['Estimated due date',date(due)],['Trimester',g<98?'First':g<196?'Second':'Third']]"),
    ("pregnancy-conception-calculator", "Pregnancy Conception Calculator",
     "Free conception date calculator: work back from your due date to estimate when conception most likely happened, with a likely window.",
     "Estimate when conception happened.",
     "Conception is usually about 266 days before the due date. Timing varies between people, so this cannot settle questions about paternity.",
     [d("due", "Due date")],
     "if(isNaN(v.due))return [['Pick a date','Choose your due date']];var x=v.due-266*DAY;return [['Likely conception date',date(x)],['Likely window',date(x-5*DAY)+' to '+date(x+2*DAY)],['Estimated first day of last period',date(v.due-280*DAY)]]"),
    ("due-date-calculator", "Due Date Calculator",
     "Free due date calculator: estimate a baby's due date from your last period, the conception date or an IVF embryo transfer date.",
     "Estimate a due date in several ways.",
     "Last period + 280 days, conception + 266 days, day 3 transfer + 263 days, day 5 transfer + 261 days. Only a small share of babies arrive on the exact date.",
     [s("m", "Work from", ("280", "First day of last period"), ("266", "Conception date"), ("263", "IVF day 3 transfer"), ("261", "IVF day 5 transfer")), d("x", "Date")],
     "if(isNaN(v.x))return [['Pick a date','Choose a date']];var due=v.x+(+v.m)*DAY;return [['Estimated due date',date(due)],['Full term from',date(due-21*DAY)+' (37 weeks)']]"),
    ("tdee-calculator", "TDEE Calculator",
     "Free TDEE calculator: estimate the calories you use in a day from your age, height, weight and activity, in calories and kilojoules.",
     "Total daily energy use, or maintenance calories.",
     "First BMR with the Mifflin-St Jeor formula, then multiplied by an activity factor. It is an estimate for adults, not for pregnancy or breastfeeding.",
     [UNIT, SEX, n("age", "Age", 30), n("h", "Height (cm)", 170), n("w", "Weight (kg)", 68),
      s("act", "Activity", ("1.375", "Light: exercise 1 to 3 days a week"), ("1.2", "Sitting most of the day"), ("1.55", "Moderate: 3 to 5 days a week"), ("1.725", "Very active: 6 to 7 days a week"), ("1.9", "Extra active: hard physical job or training"))],
     "if(v.age<18)return [['Adults only','This estimate is for people 18 and over']];var b=10*v.w+6.25*v.h-5*v.age+(v.sex=='m'?5:-161),t=b*+v.act;return [['Calories a day to stay the same',num(t,0)+' kcal'],['In kilojoules',num(t*4.184,0)+' kJ'],['At rest (BMR)',num(b,0)+' kcal']]"),
    ("macro-calculator", "Macro Calculator",
     "Free macro calculator: turn your daily calories into grams of protein, fat and carbohydrate using a split that suits the way you eat.",
     "Protein, fat and carbs from your calories.",
     "Protein and carbohydrate count as 4 calories a gram and fat as 9. Every split here stays inside Australia's reference ranges for adults.",
     [n("cal", "Calories a day", 2000), s("split", "Split (protein / fat / carbs)", ("20-30-50", "Balanced: 20 / 30 / 50"), ("25-30-45", "More protein: 25 / 30 / 45"), ("20-20-60", "More carbs: 20 / 20 / 60"), ("20-35-45", "More fat: 20 / 35 / 45"))],
     "if(v.cal<=0)return [['Check your numbers','Calories must be more than zero']];var p=v.split.split('-').map(Number),g=function(i,k){return num(v.cal*p[i]/100/k,0)+' g'};return [['Protein',g(0,4)],['Fat',g(1,9)],['Carbohydrate',g(2,4)]]"),
    ("protein-calculator", "Protein Calculator",
     "Free protein calculator: estimate how many grams of protein a day suit an adult, from body weight, sex and how often you exercise.",
     "Grams of protein a day for adults.",
     "For general health it uses Australia's recommended intake of 0.75 g per kg for women and 0.84 g for men aged 19 to 70. For regular exercise it uses 1.4 to 2 g per kg.",
     [UNIT, SEX, n("w", "Weight (kg)", 68), s("use", "Your activity", ("base", "General health"), ("ex", "I exercise regularly"))],
     "if(v.w<=0)return [['Check your numbers','Weight must be more than zero']];if(v.use=='ex')return [['Protein a day',num(v.w*1.4,0)+' to '+num(v.w*2,0)+' g'],['Per kilogram','1.4 to 2 g']];var k=v.sex=='m'?0.84:0.75;return [['Protein a day',num(v.w*k,0)+' g'],['Per kilogram',k+' g']]"),
    ("calories-burned-calculator", "Calories Burned Calculator",
     "Free calories burned calculator: pick an activity, your weight and the minutes to estimate the energy used, in calories and kilojoules.",
     "Energy used by walking, running, sport and more.",
     "Calories = MET × weight in kg × hours. MET values are from the 2024 Adult Compendium of Physical Activities. Real energy use differs from person to person.",
     [UNIT, s("met", "Activity", ("3.8", "Walking, moderate pace (4.5 to 5.5 km/h)"), ("3.5", "Walking for pleasure"), ("7.5", "Jogging, own pace"), ("8.5", "Running, about 8 km/h (5 mph)"), ("9.3", "Running, about 10 km/h (6 mph)"), ("4.0", "Cycling, easy (under 16 km/h)"), ("7.0", "Cycling, general"), ("6.0", "Swimming, leisurely"), ("8.0", "Swimming, freestyle, medium"), ("3.5", "Weight training"), ("6.0", "Circuit training, body weight"), ("11.0", "Skipping rope"), ("7.0", "Soccer, casual"), ("6.8", "Tennis, general"), ("7.5", "Basketball, general")),
      n("w", "Weight (kg)", 68), n("min", "Minutes", 30)],
     "if(v.w<=0||v.min<0)return [['Check your numbers','Enter a weight and a time']];var k=+v.met*v.w*v.min/60;return [['Calories used',num(k,0)+' kcal'],['In kilojoules',num(k*4.184,0)+' kJ'],['MET value',num(+v.met,1)]]"),
    ("target-heart-rate-calculator", "Target Heart Rate Calculator",
     "Free target heart rate calculator: see your estimated maximum heart rate and the zones for moderate and vigorous exercise by age.",
     "Heart rate zones for exercise, by age.",
     "Maximum heart rate is estimated as 220 minus your age. Moderate exercise is 50 to 70% of that and vigorous is 70 to 85%. Some medicines change heart rate.",
     [n("age", "Age", 35)],
     "if(v.age<10||v.age>100)return [['Check your age','Enter an age from 10 to 100']];var m=220-v.age,z=function(a,b){return num(m*a,0)+' to '+num(m*b,0)+' beats a minute'};return [['Moderate zone',z(.5,.7)],['Vigorous zone',z(.7,.85)],['Estimated maximum',num(m,0)+' beats a minute']]"),
    ("ovulation-calculator", "Ovulation Calculator",
     "Free ovulation calculator: estimate your ovulation day and fertile window from the first day of your last period and your cycle length.",
     "Estimate ovulation and fertile days.",
     "Ovulation usually happens about 10 to 16 days before the next period, and sperm can live for up to 7 days. It is a guess from dates, not a test, and must not be used to avoid pregnancy.",
     [d("lmp", "First day of last period"), n("cyc", "Cycle length (days)", 28)],
     "if(isNaN(v.lmp))return [['Pick a date','Choose the first day of your last period']];if(v.cyc<21||v.cyc>45)return [['Check your cycle','This tool works for cycles of 21 to 45 days']];var nx=v.lmp+v.cyc*DAY;return [['Estimated ovulation',date(nx-14*DAY)],['Ovulation likely between',date(nx-16*DAY)+' and '+date(nx-10*DAY)],['Possible fertile days',date(Math.max(nx-23*DAY,v.lmp))+' to '+date(nx-10*DAY)],['Next period expected',date(nx)]]"),
    ("period-calculator", "Period Calculator",
     "Free period calculator: estimate the dates of your next three periods from your last period, cycle length and how long it lasts.",
     "When your next periods may start.",
     "Each period is counted one cycle length after the last. Cycles often vary by a few days, so treat the dates as a guide.",
     [d("lmp", "First day of last period"), n("cyc", "Cycle length (days)", 28), n("len", "Period lasts (days)", 5)],
     "if(isNaN(v.lmp))return [['Pick a date','Choose the first day of your last period']];if(v.cyc<15||v.cyc>90||v.len<1||v.len>15)return [['Check your numbers','Enter a cycle of 15 to 90 days and a period of 1 to 15 days']];return [1,2,3].map(function(k){var a=v.lmp+k*v.cyc*DAY;return [['Next period','Period after that','Third period'][k-1],date(a)+' to '+date(a+(v.len-1)*DAY)]})"),
    ("waist-to-height-ratio-calculator", "Waist to Height Ratio Calculator",
     "Free waist to height ratio calculator: divide your waist by your height and see which NICE band the result falls in for adults.",
     "Waist size compared with height.",
     "Ratio = waist ÷ height, both in centimetres. NICE bands for adults: 0.4 to 0.49 healthy, 0.5 to 0.59 increased, 0.6 or more high.",
     [n("waist", "Waist (cm)", 80), n("h", "Height (cm)", 170)],
     "var x=v.waist/v.h,y=Math.round(x*100)/100,band=y<0.4?'Below the healthy band':y<0.5?'Healthy':y<0.6?'Increased':'High';return [['Waist to height ratio',y.toFixed(2)],['NICE band',band],['Half your height',num(v.h/2,1)+' cm']]"),
    ("one-rep-max-calculator", "One Rep Max Calculator",
     "Free one rep max calculator: estimate the most you could lift once from the weight and reps you completed, using two common formulas.",
     "Estimate your maximum single lift.",
     "Epley: weight × (1 + reps ÷ 30). Brzycki: weight × 36 ÷ (37 − reps). Estimates are best with 10 reps or fewer.",
     [n("w", "Weight lifted (kg or lb)", 100), n("reps", "Reps completed (1 to 12)", 5)],
     "var w=v.w,r=v.reps,e=r==1?w:w*(1+r/30),b=r==1?w:w*36/(37-r);return [['One rep max (Epley)',num(e,1)],['One rep max (Brzycki)',num(b,1)],['80% of the Epley figure',num(e*0.8,1)]]"),
    ("steps-to-distance-calculator", "Steps to Distance Calculator",
     "Free steps to distance calculator: convert your daily step count into kilometres and miles using your own stride length.",
     "How far your steps take you.",
     "Distance = steps × stride length. To measure your stride, walk 10 steps, measure the distance and divide by 10.",
     [n("steps", "Number of steps", 10000), n("stride", "Stride length (cm)", 75)],
     "var km=v.steps*v.stride/100000;return [['Kilometres',num(km)],['Miles',num(km/1.609344)]]"),
]

MATHS = [
    ("scientific-calculator", "Scientific Calculator",
     "Free online scientific calculator with brackets, powers, roots, logarithms, trigonometry, factorials, pi and e. Works on any phone.",
     "A scientific calculator in your browser.",
     "Type a sum or use the buttons. Use ^ for powers and ! for factorials. Brackets are worked out first. log is base 10 and ln is natural.",
     [t("x", "Your sum", "(2+3)*4^2"), s("deg", "Angles", ("deg", "Degrees"), ("rad", "Radians"))],
     "return [['Result',science(v.x,v.deg=='deg')]]"),
    ("fraction-calculator", "Fraction Calculator",
     "Free fraction calculator: add, subtract, multiply or divide two fractions and see the simplified answer, mixed number and decimal.",
     "Add, subtract, multiply and divide fractions.",
     "To add or subtract, both fractions are given the same bottom number. The answer is simplified with the greatest common divisor.",
     [n("a", "First: top", 1), n("b", "First: bottom", 2), s("op", "Do", ("+", "Add"), ("-", "Subtract"), ("*", "Multiply"), ("/", "Divide")), n("c", "Second: top", 1), n("d", "Second: bottom", 3)],
     "var x,y;if(v.op=='*'){x=v.a*v.c;y=v.b*v.d}else if(v.op=='/'){x=v.a*v.d;y=v.b*v.c}else{x=v.a*v.d+(v.op=='+'?1:-1)*v.c*v.b;y=v.b*v.d}if(!y||!v.b||!v.d)return [['Check','The bottom number cannot be zero']];var g=gcd(x,y)*(y<0?-1:1);x/=g;y/=g;var w=Math.trunc(x/y),rest=Math.abs(x%y);return [['Answer',y==1?String(x):x+'/'+y],['Mixed number',rest&&w?w+' '+rest+'/'+y:(y==1?String(x):x+'/'+y)],['Decimal',num(x/y,6)]]"),
    ("percentage-calculator", "Percentage Calculator",
     "Free percentage calculator: find a percent of a number, what percent one number is of another, and the percentage change between two.",
     "The percentage sums you use most.",
     "A percent is a part out of 100. Change is the difference divided by the starting number.",
     [n("a", "Number A", 20), n("b", "Number B", 80)],
     "return [[v.a+'% of '+v.b,num(v.a*v.b/100,4)],[v.a+' is this share of '+v.b,num(v.a/v.b*100,4)+'%'],['Change from '+v.a+' to '+v.b,num((v.b-v.a)/Math.abs(v.a)*100,4)+'%'],[v.b+' plus '+v.a+'%',num(v.b*(1+v.a/100),4)],[v.b+' minus '+v.a+'%',num(v.b*(1-v.a/100),4)]]"),
    ("random-number-generator", "Random Number Generator",
     "Free random number generator: pick one or many whole numbers between any two values, with or without repeats, for draws and games.",
     "Pick random whole numbers.",
     "Numbers come from your browser's secure random source. Nothing is saved or sent anywhere.",
     [n("lo", "Lowest", 1), n("hi", "Highest", 100), n("k", "How many", 1), c("uni", "No repeats", False)],
     "var lo=Math.ceil(v.lo),hi=Math.floor(v.hi),span=hi-lo+1,k=Math.min(Math.max(1,Math.floor(v.k)),1000);if(span<1)return [['Check','Highest must be at least the lowest']];if(span>4294967296)return [['Check','That range is too big']];if(v.uni)k=Math.min(k,span);var out=[],seen={};while(out.length<k){var x=lo+rand(span);if(v.uni&&seen[x])continue;seen[x]=1;out.push(x)}return [['Your numbers',out.join(', ')]]"),
    ("triangle-calculator", "Triangle Calculator",
     "Free triangle calculator: enter three sides to find the area, perimeter and all three angles, and see what kind of triangle it is.",
     "Area and angles from three sides.",
     "Area uses Heron's formula and the angles use the law of cosines. Any two sides must add up to more than the third.",
     [n("a", "Side a", 3), n("b", "Side b", 4), n("c", "Side c", 5)],
     "var a=v.a,b=v.b,c=v.c;if(!(a+b>c&&a+c>b&&b+c>a))return [['Not a triangle','Two sides must add up to more than the third']];var p=a+b+c,h=p/2,ang=function(x,y,z){return Math.acos((y*y+z*z-x*x)/(2*y*z))*180/Math.PI},A=ang(a,b,c),B=ang(b,a,c),C=180-A-B,mx=Math.max(A,B,C);return [['Area',num(Math.sqrt(h*(h-a)*(h-b)*(h-c)),4)],['Perimeter',num(p,4)],['Angles A, B, C',num(A)+'°, '+num(B)+'°, '+num(C)+'°'],['Type',(a==b&&b==c?'Equilateral':a==b||b==c||a==c?'Isosceles':'Scalene')+(Math.abs(mx-90)<.01?', right angled':mx>90?', obtuse':', acute')]]"),
    ("standard-deviation-calculator", "Standard Deviation Calculator",
     "Free standard deviation calculator: paste a list of numbers to get the mean, median, variance and sample and population deviation.",
     "Mean and spread of a list of numbers.",
     "Variance is the average squared distance from the mean. Use the sample figure when your numbers are only part of a larger group.",
     [a("x", "Numbers (spaces, commas or new lines)", "4 8 15 16 23 42")],
     "var x=v.x.split(/[\\s,;]+/).filter(Boolean).map(Number);if(x.length<2||x.some(isNaN))return [['Check','Enter at least two numbers']];var k=x.length,sum=x.reduce(function(p,q){return p+q}),m=sum/k,ss=x.reduce(function(p,q){return p+(q-m)*(q-m)},0),o=x.slice().sort(function(p,q){return p-q}),h=k>>1;return [['Sample standard deviation',num(Math.sqrt(ss/(k-1)),4)],['Population standard deviation',num(Math.sqrt(ss/k),4)],['Mean',num(m,4)],['Median',num(k%2?o[h]:(o[h-1]+o[h])/2,4)],['Sample variance',num(ss/(k-1),4)],['Count and sum',k+' numbers, sum '+num(sum,4)]]"),
    ("average-calculator", "Average Calculator",
     "Free average calculator: paste a list of numbers to get the mean, median, mode, range, sum and count in one go on any phone.",
     "Mean, median, mode and range.",
     "The mean is the sum divided by the count. The median is the middle value in order, the mode is the most common and the range is the largest minus the smallest.",
     [a("x", "Numbers (spaces, commas or new lines)", "4 8 8 15 16 23 42")],
     "var x=v.x.split(/[\\s,;]+/).filter(Boolean).map(Number);if(!x.length||x.some(isNaN))return [['Check','Enter numbers only']];var o=x.slice().sort(function(p,q){return p-q}),k=o.length,h=k>>1,sum=o.reduce(function(p,q){return p+q}),seen={},top=0;o.forEach(function(y){seen[y]=(seen[y]||0)+1;top=Math.max(top,seen[y])});var mode=Object.keys(seen).filter(function(y){return seen[y]==top}).map(Number).sort(function(p,q){return p-q});return [['Mean (average)',num(sum/k,4)],['Median',num(k%2?o[h]:(o[h-1]+o[h])/2,4)],['Mode',top<2?'No mode':mode.join(', ')],['Range',num(o[k-1]-o[0],4)],['Sum',num(sum,4)],['Count',String(k)]]"),
    ("area-calculator", "Area Calculator",
     "Free area calculator: find the area of a rectangle, triangle, circle or trapezoid from its measurements, in any unit you like.",
     "Area of common shapes.",
     "Rectangle: a × b. Triangle: half of base × height. Circle: pi × radius squared. Trapezoid: average of the two parallel sides × height. Use one unit for every box.",
     [s("shape", "Shape", ("rect", "Rectangle"), ("tri", "Triangle"), ("circ", "Circle"), ("trap", "Trapezoid")), n("a", "a: length, base or radius", 5), n("b", "b: width or height", 3), n("c", "c: top side (trapezoid only)", 4)],
     "var s=v.shape,A=v.a,B=v.b,C=v.c;if(A<=0||(s!='circ'&&B<=0)||(s=='trap'&&C<=0))return [['Check your numbers','Measurements must be more than zero']];var r=s=='rect'?A*B:s=='tri'?A*B/2:s=='circ'?Math.PI*A*A:(A+C)/2*B;var rows=[['Area (square units)',num(r,4)]];if(s=='rect')rows.push(['Perimeter',num(2*(A+B),4)]);if(s=='circ')rows.push(['Circumference',num(2*Math.PI*A,4)]);return rows"),
    ("volume-calculator", "Volume Calculator",
     "Free volume calculator: work out the volume of a box, cylinder, sphere or cone from its size, and see it in litres when using cm.",
     "Volume of common shapes.",
     "Box: length × width × height. Cylinder: pi × radius² × height. Sphere: 4/3 × pi × radius³. Cone: one third of the matching cylinder. Litres assume centimetres.",
     [s("shape", "Shape", ("box", "Box"), ("cyl", "Cylinder"), ("sph", "Sphere"), ("cone", "Cone")), n("a", "a: length or radius (cm)", 30), n("b", "b: width (box) (cm)", 20), n("h", "Height (cm)", 10)],
     "var s=v.shape,A=v.a,B=v.b,H=v.h;if(A<=0||(s=='box'&&B<=0)||(s!='sph'&&H<=0))return [['Check your numbers','Measurements must be more than zero']];var r=s=='box'?A*B*H:s=='cyl'?Math.PI*A*A*H:s=='sph'?4/3*Math.PI*A*A*A:Math.PI*A*A*H/3;return [['Volume',num(r,2)+' cm³'],['In litres',num(r/1000,3)+' L'],['In cubic metres',num(r/1e6,6)+' m³']]"),
    ("ratio-calculator", "Ratio Calculator",
     "Free ratio calculator: solve for the missing number in two equal ratios and simplify any ratio such as a recipe, mix or screen size.",
     "Solve and simplify ratios.",
     "A : B = C : D, so D = B × C ÷ A. To simplify, both sides are divided by their greatest common divisor.",
     [n("a", "A", 16), n("b", "B", 9), n("c", "C (the new first value)", 1920)],
     "if(!v.a)return [['Check your numbers','A cannot be zero']];var d=v.b*v.c/v.a,rows=[['D (so that A : B = C : D)',num(d,4)]];if(v.a%1==0&&v.b%1==0){var g=gcd(v.a,v.b);rows.push(['A : B simplified',v.a/g+' : '+v.b/g])}rows.push(['A ÷ B',num(v.b?v.a/v.b:NaN,4)]);return rows"),
    ("lcm-gcf-calculator", "LCM and GCF Calculator",
     "Free LCM and GCF calculator: enter whole numbers to find the least common multiple and the greatest common factor of the list.",
     "Least common multiple and greatest common factor.",
     "The greatest common factor is the largest number that divides them all. The least common multiple is the smallest number they all divide into.",
     [t("x", "Whole numbers (spaces or commas)", "12, 18, 30")],
     "var x=v.x.split(/[\\s,;]+/).filter(Boolean).map(Number);if(x.length<2||x.some(function(y){return !(y>0&&y%1==0&&y<=1e9)}))return [['Check','Enter two or more whole numbers above zero']];var g=x.reduce(gcd),l=x.reduce(function(p,q){return p/gcd(p,q)*q});return [['Least common multiple (LCM)',l>Number.MAX_SAFE_INTEGER?'Too large to show exactly':num(l,0)],['Greatest common factor (GCF)',num(g,0)]]"),
    ("rounding-calculator", "Rounding Calculator",
     "Free rounding calculator: round a number to decimal places, significant figures or the nearest whole, ten, hundred or thousand.",
     "Round a number the way you need.",
     "If the next digit is 5 or more, the digit you keep goes up by one. For negative numbers this tool rounds halves away from zero.",
     [n("x", "Number", 1234.5678), s("how", "Round to", ("dp", "Decimal places"), ("sf", "Significant figures"), ("near", "Nearest multiple of")), n("k", "Places, figures or multiple", 2)],
     "var x=v.x,k=v.k,m=Math.abs(x),sign=x<0?-1:1,round=function(y,p){return +(Math.round(+(y+'e'+p))+'e'+(-p))},r;if(v.how=='dp'){if(k<0||k>10||k%1)return [['Check','Use 0 to 10 decimal places']];r=round(m,k)}else if(v.how=='sf'){if(k<1||k>15||k%1)return [['Check','Use 1 to 15 significant figures']];r=+m.toPrecision(k)}else{if(k<=0)return [['Check','The multiple must be more than zero']];r=Math.round(m/k)*k;r=+r.toPrecision(12)}return [['Rounded',String(sign*r)],['Difference',num(sign*r-x,8)]]"),
    ("circle-calculator", "Circle Calculator",
     "Free circle calculator: enter the radius, diameter, circumference or area of a circle and get all of the others at once.",
     "Every circle measurement from one of them.",
     "Diameter = 2 × radius, circumference = 2 × pi × radius, and area = pi × radius². Whatever you enter is first turned into the radius.",
     [s("from", "I know the", ("r", "Radius"), ("d", "Diameter"), ("c", "Circumference"), ("a", "Area")), n("x", "Value", 5)],
     "var f=v['from'],x=v.x,r=f=='r'?x:f=='d'?x/2:f=='c'?x/(2*Math.PI):Math.sqrt(x/Math.PI);return [['Area',num(Math.PI*r*r,4)],['Circumference',num(2*Math.PI*r,4)],['Radius',num(r,4)],['Diameter',num(2*r,4)]]"),
    ("pythagorean-theorem-calculator", "Pythagorean Theorem Calculator",
     "Free Pythagorean theorem calculator: find the hypotenuse of a right triangle from two legs, or a missing leg from the hypotenuse.",
     "The missing side of a right triangle.",
     "In a right triangle a² + b² = c², where c is the side opposite the right angle. A missing leg is the square root of c² minus the other leg².",
     [s("find", "Find", ("c", "Hypotenuse (from two legs)"), ("leg", "A leg (from hypotenuse and one leg)")), n("x", "First leg, or the hypotenuse", 3), n("y", "Other leg", 4)],
     "if(v.find=='leg'&&v.x<=v.y)return [['Check your numbers','The hypotenuse must be longer than the leg']];var r=v.find=='c'?Math.sqrt(v.x*v.x+v.y*v.y):Math.sqrt(v.x*v.x-v.y*v.y),a=v.find=='c'?v.x:r,b=v.y;return [[v.find=='c'?'Hypotenuse':'Missing side',num(r,4)],['Area',num(a*b/2,4)],['Perimeter',num(v.find=='c'?v.x+v.y+r:v.x+v.y+r,4)]]"),
    ("quadratic-formula-calculator", "Quadratic Formula Calculator",
     "Free quadratic formula calculator: enter a, b and c to solve ax² + bx + c = 0, including equations with complex roots, with the vertex.",
     "Solve a quadratic equation.",
     "x = (−b ± √(b² − 4ac)) ÷ 2a. When b² − 4ac is negative the two roots are complex numbers.",
     [n("a", "a (the x² number)", 1), n("b", "b (the x number)", -3), n("c", "c (the constant)", 2)],
     "if(!v.a)return [['Check your numbers','a cannot be zero']];var D=v.b*v.b-4*v.a*v.c,h=-v.b/(2*v.a),f=function(y){return num(Math.abs(y)<1e-12?0:y,6)},one,two;if(D>=0){var q=Math.sqrt(D)/(2*v.a);one=f(h+q);two=f(h-q)}else{var im=f(Math.sqrt(-D)/Math.abs(2*v.a)),re=f(h);one=re+' + '+im+'i';two=re+' - '+im+'i'}return [['First root',one],['Second root',two],['Discriminant',f(D)],['Vertex','('+f(h)+', '+f(v.c-v.b*v.b/(4*v.a))+')']]"),
    ("roman-numeral-converter", "Roman Numeral Converter",
     "Free Roman numeral converter: turn a number from 1 to 3999 into Roman numerals, or a Roman numeral back into an ordinary number.",
     "Numbers to Roman numerals and back.",
     "Symbols are added from largest to smallest. A smaller symbol before a larger one is subtracted, as in IV for 4 and CM for 900. Only the standard spellings are accepted.",
     [t("x", "Number or Roman numeral", "2026")],
     "var T=[[1000,'M'],[900,'CM'],[500,'D'],[400,'CD'],[100,'C'],[90,'XC'],[50,'L'],[40,'XL'],[10,'X'],[9,'IX'],[5,'V'],[4,'IV'],[1,'I']],to=function(k){var o='';T.forEach(function(p){while(k>=p[0]){o+=p[1];k-=p[0]}});return o},x=String(v.x).trim().toUpperCase();if(/^[0-9]+$/.test(x)){var k=+x;if(k<1||k>3999)return [['Check your numbers','Enter 1 to 3999']];return [['Roman numeral',to(k)]]}var i=0,sum=0;T.forEach(function(p){while(x.substr(i,p[1].length)==p[1]){sum+=p[0];i+=p[1].length}});if(!x||i<x.length||sum>3999||to(sum)!=x)return [['Check your numbers','That is not a standard Roman numeral']];return [['Number',String(sum)]]"),
]

EVERYDAY = [
    ("age-calculator", "Age Calculator",
     "Free age calculator: find an exact age in years, months and days from a date of birth, the total days lived and the next birthday.",
     "Exact age from a date of birth.",
     "It counts whole years, then whole months, then the days left over.",
     [d("b", "Date of birth", "1995-06-15"), d("on", "Age on (leave for today)")],
     "var on=isNaN(v.on)?today():v.on;if(!(v.b<=on))return [['Check','Choose a birth date before the other date']];var A=ymd(v.b,on),B=new Date(v.b),y=new Date(on).getUTCFullYear(),bday=function(y){var m=B.getUTCMonth();return Date.UTC(y,m,Math.min(B.getUTCDate(),new Date(Date.UTC(y,m+1,0)).getUTCDate()))},next=bday(y);if(next<on)next=bday(y+1);return [['Age',A[0]+' years '+A[1]+' months '+A[2]+' days'],['Total days',num((on-v.b)/DAY,0)],['Days to next birthday',num((next-on)/DAY,0)]]"),
    ("date-calculator", "Date Calculator",
     "Free date calculator: count the days, weeks and weekdays between two dates, or add and subtract days from any starting date.",
     "Days between dates, or a date plus days.",
     "Weekdays are Monday to Friday and do not allow for public holidays. The end date is not counted.",
     [d("a", "Start date", "2026-01-01"), d("b", "End date", "2026-12-31"), n("add", "Days to add to the start (use minus to subtract)", 90)],
     "if(isNaN(v.a))return [['Pick a date','Choose a start date']];var out=[];if(!isNaN(v.b)){var lo=Math.min(v.a,v.b),hi=Math.max(v.a,v.b),k=(hi-lo)/DAY,w=0;for(var i=0;i<k&&i<200000;i++){var g=new Date(lo+i*DAY).getUTCDay();if(g&&g<6)w++}out.push(['Days between',num(k,0)],['Weeks',Math.floor(k/7)+' weeks '+k%7+' days'],['Weekdays',num(w,0)])}out.push(['Start date plus '+v.add+' days',date(v.a+v.add*DAY)]);return out"),
    ("time-calculator", "Time Calculator",
     "Free time calculator: add or subtract hours, minutes and seconds and see the answer as a duration and as total hours or minutes.",
     "Add or subtract amounts of time.",
     "Everything is turned into seconds, added or subtracted, then turned back into hours, minutes and seconds.",
     [n("h1", "First: hours", 2), n("m1", "First: minutes", 45), n("s1", "First: seconds", 0), s("op", "Do", ("1", "Add"), ("-1", "Subtract")), n("h2", "Second: hours", 1), n("m2", "Second: minutes", 30), n("s2", "Second: seconds", 0)],
     "var x=v.h1*3600+v.m1*60+v.s1+(+v.op)*(v.h2*3600+v.m2*60+v.s2);return [['Answer',(x<0?'minus ':'')+hms(Math.abs(x))],['In hours',num(x/3600,4)],['In minutes',num(x/60,2)]]"),
    ("hours-calculator", "Hours Calculator",
     "Free work hours calculator: enter start time, finish time and unpaid break to get hours worked and the pay before tax for the shift.",
     "Hours worked in a shift.",
     "If the finish time is earlier than the start, the shift is treated as running past midnight.",
     [("in", "Start time", "time", "09:00"), ("finish", "Finish time", "time", "17:30"), n("br", "Unpaid break (minutes)", 30), n("rate", "Hourly pay (optional)", 0)],
     "var mm=function(x){var p=String(x).split(':');return +p[0]*60+ +p[1]},k=mm(v.finish)-mm(v['in']);if(k<0)k+=1440;k=Math.max(0,k-v.br);var o=[['Hours worked',Math.floor(k/60)+' h '+k%60+' min'],['As a decimal',num(k/60)]];if(v.rate)o.push(['Pay before tax',money(k/60*v.rate)]);return o"),
    ("gpa-calculator", "GPA Calculator",
     "Free GPA calculator: enter each course grade and its credit points to get your grade point average on the common 4.0 scale.",
     "Grade point average on a 4.0 scale.",
     "Each grade is turned into points (A = 4, B = 3 and so on), multiplied by credits, then divided by total credits. Schools differ, so check your own scale.",
     [a("x", "One course per line: grade, credits", "A 4\nB+ 3\nA- 3\nC 2")],
     "var P={'A+':4,A:4,'A-':3.7,'B+':3.3,B:3,'B-':2.7,'C+':2.3,C:2,'C-':1.7,'D+':1.3,D:1,F:0},s=0,k=0,bad=0;lines(v.x).forEach(function(r){var g=P[r[0].toUpperCase()],cr=+(r[1]||1);if(g==null||!(cr>=0))bad++;else{s+=g*cr;k+=cr}});if(!k)return [['Check','Write lines like: A 3']];return [['GPA',num(s/k)],['Total credits',num(k)]].concat(bad?[['Lines not understood',String(bad)]]:[])"),
    ("grade-calculator", "Grade Calculator",
     "Free grade calculator: find your weighted course mark so far and the score you need on the rest to reach the final grade you want.",
     "Weighted mark and what you still need.",
     "Each score is multiplied by its weight. The needed score is what the remaining weight must average to reach your target.",
     [a("x", "One task per line: score %, weight %", "78 20\n85 30"), n("goal", "Target final mark (%)", 80)],
     "var s=0,w=0;lines(v.x).forEach(function(r){var a=+r[0],b=+r[1];if(a>=0&&b>=0){s+=a*b;w+=b}});if(!w)return [['Check','Write lines like: 78 20']];var o=[['Mark so far',num(s/w)+'%'],['Weight done',num(w)+'%']];if(w<100)o.push(['Needed on the remaining '+num(100-w)+'%',num((v.goal*100-s)/(100-w))+'%']);return o"),
    ("subnet-calculator", "Subnet Calculator",
     "Free IPv4 subnet calculator: enter an address and prefix to get the network, broadcast, subnet mask and usable host range.",
     "IPv4 network details from a CIDR prefix.",
     "The prefix says how many bits belong to the network. The first and last addresses are kept for the network and broadcast, except on /31 and /32.",
     [t("ip", "IP address", "192.168.1.10"), n("p", "Prefix length (0 to 32)", 24)],
     "var q=String(v.ip).trim().split('.');if(q.length!=4||q.some(function(x){return !/^\\d{1,3}$/.test(x)||x>255})||v.p<0||v.p>32||v.p%1)return [['Check','Enter an address like 192.168.1.10 and a prefix from 0 to 32']];var ip=q.reduce(function(x,y){return x*256+ +y},0),size=Math.pow(2,32-v.p),net=Math.floor(ip/size)*size,end=net+size-1,f=function(x){return [x/16777216>>>0,(x/65536>>>0)%256,(x/256>>>0)%256,x%256].join('.')};return [['Network',f(net)+'/'+v.p],['Subnet mask',f(4294967296-size)],['Broadcast',f(end)],['Usable range',v.p>30?f(net)+' to '+f(end):f(net+1)+' to '+f(end-1)],['Usable hosts',num(v.p>30?size:size-2,0)]]"),
    ("password-generator", "Password Generator",
     "Free password generator: make long random passwords with letters, numbers and symbols. Created on your device and never sent anywhere.",
     "Make a strong random password.",
     "Longer is stronger. Use a different password for every account and keep them in a password manager. Nothing here is saved or sent.",
     [n("k", "Length", 18), c("lo", "Small letters"), c("up", "Capital letters"), c("di", "Numbers"), c("sy", "Symbols")],
     "var set=(v.lo?'abcdefghijkmnopqrstuvwxyz':'')+(v.up?'ABCDEFGHJKLMNPQRSTUVWXYZ':'')+(v.di?'23456789':'')+(v.sy?'!@#$%^&*()-_=+?':'');if(!set)return [['Check','Tick at least one box']];var k=Math.min(Math.max(8,Math.floor(v.k)),128),o='';for(var i=0;i<k;i++)o+=set[rand(set.length)];var bits=k*Math.log2(set.length);return [['Password',o],['Strength',bits>=100?'Very strong':bits>=75?'Strong':'Fair: make it longer']]"),
    ("conversion-calculator", "Conversion Calculator",
     "Free unit converter for length, weight, temperature, area, volume, speed and data: type a value and choose the units to convert.",
     "Convert common units.",
     "Metric and US or imperial units use their exact definitions. Cups, gallons and pints are US sizes.",
     [n("x", "Value", 1), s("from", "From"), s("to", "To")],
     "return [['Result',convert(v.x,v.from,v.to)]]"),
    ("fuel-cost-calculator", "Fuel Cost Calculator",
     "Free fuel cost calculator: enter trip distance, your car's fuel use and the fuel price to see the trip cost and cost per person.",
     "What a trip will cost in fuel.",
     "Fuel needed = distance × fuel use per 100 km ÷ 100, or distance ÷ miles per gallon. Cost = fuel × price. Traffic, load and speed change real use.",
     [s("u", "Units", ("km", "km, L/100 km, price per litre"), ("us", "miles, US mpg, price per gallon")), n("dist", "Trip distance", 300), n("use", "Fuel use (L/100 km or mpg)", 8), n("price", "Fuel price (per litre or gallon)", 2), n("who", "People sharing", 1)],
     "if(v.dist<0||v.use<=0||v.price<0||v.who<1)return [['Check your numbers','Fuel use must be more than zero and at least 1 person']];var f=v.u=='km'?v.dist*v.use/100:v.dist/v.use,c=f*v.price;return [['Trip fuel cost',money(c)],['Fuel needed',num(f)+(v.u=='km'?' L':' gallons')],['Cost per person',money(c/v.who)]]"),
    ("sleep-calculator", "Sleep Calculator",
     "Free sleep calculator: enter when you need to wake up and how long you take to fall asleep to get the bedtime for 7, 8 or 9 hours.",
     "What time to go to bed.",
     "Bedtime = wake time minus the hours of sleep minus the minutes it takes you to fall asleep. Adults are advised to get at least 7 hours.",
     [("wake", "Wake up at", "time", "07:00"), n("fall", "Minutes to fall asleep", 15)],
     "if(!v.wake||v.fall<0||v.fall>180)return [['Check your numbers','Enter a wake time and 0 to 180 minutes']];var p=v.wake.split(':'),w=+p[0]*60+ +p[1],at=function(h){var m=((w-h*60-v.fall)%1440+1440)%1440,H=Math.floor(m/60),M=Math.round(m%60);return (H%12||12)+':'+(M<10?'0':'')+M+(H<12?' am':' pm')};return [['Bedtime for 8 hours',at(8)],['For 7 hours',at(7)],['For 9 hours',at(9)]]"),
    ("day-of-the-week-calculator", "Day of the Week Calculator",
     "Free day of the week calculator: pick any date to see which weekday it falls on, the day of the year and how far away it is.",
     "Which weekday is any date?",
     "It uses the Gregorian calendar. The day number counts from 1 January of the same year.",
     [d("x", "Date", "2027-01-01")],
     "if(isNaN(v.x))return [['Pick a date','Choose any date']];var x=new Date(v.x),n=Math.round((v.x-Date.UTC(x.getUTCFullYear(),0,1))/DAY)+1,diff=Math.round((v.x-today())/DAY);return [['Day of the week',x.toLocaleDateString(undefined,{weekday:'long',timeZone:'UTC'})],['Date',date(v.x)],['Day of the year',String(n)],['From today',diff==0?'That is today':diff>0?diff+' days ahead':-diff+' days ago']]"),
    ("speed-calculator", "Speed Calculator",
     "Free speed calculator: enter distance and time to get your average speed in kilometres per hour, miles per hour and metres a second.",
     "Average speed from distance and time.",
     "Speed = distance ÷ time. One mile is 1.609344 km, and 1 metre a second is 3.6 km/h.",
     [n("dist", "Distance", 100), s("unit", "Distance in", ("km", "Kilometres"), ("mi", "Miles"), ("m", "Metres")), n("hr", "Hours", 1), n("min", "Minutes", 15), n("sec", "Seconds", 0)],
     "var t=v.hr*3600+v.min*60+v.sec,m=v.dist*(v.unit=='km'?1000:v.unit=='mi'?1609.344:1);if(t<=0||v.dist<0)return [['Check your numbers','Time must be more than zero']];var s=m/t;return [['Kilometres per hour',num(s*3.6)],['Miles per hour',num(s*3600/1609.344)],['Metres a second',num(s)]]"),
    ("electricity-cost-calculator", "Electricity Cost Calculator",
     "Free electricity cost calculator: enter an appliance's watts, hours of use and your price per kWh to see what it costs to run.",
     "What an appliance costs to run.",
     "Energy in kWh = watts × hours ÷ 1000. Cost = kWh × your price. Use the price on your bill. Appliances that cycle on and off use less than their label.",
     [n("w", "Power (watts)", 2000), n("h", "Hours used a day", 3), n("days", "Number of days", 30), n("price", "Price per kWh", 0.3)],
     "var k=v.w*v.h*v.days/1000;return [['Cost for this period',money(k*v.price)],['Energy used',num(k)+' kWh'],['Cost per year at this use',money(v.w*v.h*365/1000*v.price)]]"),
    ("ohms-law-calculator", "Ohm's Law Calculator",
     "Free Ohm's law calculator: enter any two of voltage, current and resistance to find the third, plus the power in watts.",
     "Voltage, current, resistance and power.",
     "V = I × R and P = V × I. This is for simple direct current circuits. Ask a licensed electrician before any mains wiring work.",
     [s("know", "I know", ("vi", "Volts and amps"), ("vr", "Volts and ohms"), ("ir", "Amps and ohms")), n("x", "First value", 12), n("y", "Second value", 2)],
     "var x=v.x,y=v.y,V=v.know=='ir'?x*y:x,I=v.know=='vi'?y:v.know=='vr'?x/y:x,R=v.know=='vi'?x/y:y,u={Voltage:num(V,4)+' V',Current:num(I,4)+' A',Resistance:num(R,4)+' Ω'},first=v.know=='vi'?'Resistance':v.know=='vr'?'Current':'Voltage',rows=[[first,u[first]],['Power',num(V*I,4)+' W']];for(var k in u)if(k!=first)rows.push([k,u[k]]);return rows"),
    ("fuel-consumption-calculator", "Fuel Consumption Calculator",
     "Free fuel consumption calculator: enter distance and fuel used to get litres per 100 km, km per litre and miles per gallon.",
     "How much fuel your car really uses.",
     "L/100 km = litres ÷ kilometres × 100. A US gallon is 3.785411784 L and an imperial (UK) gallon is 4.54609 L. Fill the tank both times for the best figure.",
     [s("u", "Units", ("km", "Kilometres and litres"), ("us", "Miles and US gallons"), ("uk", "Miles and UK gallons")), n("dist", "Distance driven", 500), n("fuel", "Fuel used", 40)],
     "var km=v.u=='km'?v.dist:v.dist*1.609344,L=v.u=='km'?v.fuel:v.fuel*(v.u=='us'?3.785411784:4.54609),c=L/km*100;return [['Litres per 100 km',num(c)],['Kilometres per litre',num(km/L)],['Miles per US gallon',num(235.214583/c)],['Miles per UK gallon',num(282.480936/c)]]"),
    ("ev-charging-cost-calculator", "EV Charging Cost Calculator",
     "Free EV charging cost calculator: enter battery size, start and target charge, losses and price per kWh to see what a charge costs.",
     "What it costs to charge an electric car.",
     "Energy added = battery size × the change in charge. Charging losses mean you pay for a little more than reaches the battery.",
     [n("size", "Usable battery size (kWh)", 60), n("from", "Charge now (%)", 20), n("to", "Charge to (%)", 80), n("loss", "Charging losses (%)", 10), n("price", "Price per kWh", 0.3)],
     "if(v.to<=v['from'])return [['Check your numbers','The target must be higher than the charge now']];var add=v.size*(v.to-v['from'])/100,wall=add/(1-v.loss/100);return [['Cost to charge',money(wall*v.price)],['Energy from the wall',num(wall)+' kWh'],['Added to the battery',num(add)+' kWh']]"),
    ("unit-price-calculator", "Unit Price Calculator",
     "Free unit price calculator: compare two pack sizes and prices to see which is better value per 100 grams, millilitres or items.",
     "Which pack is better value?",
     "Price per 100 = price ÷ pack size × 100. Use the same unit for both packs.",
     [n("p1", "Item A price", 4), n("q1", "Item A size (g, mL or count)", 500), n("p2", "Item B price", 7), n("q2", "Item B size (same unit)", 1000)],
     "var a=v.p1/v.q1*100,b=v.p2/v.q2*100,same=Math.abs(a-b)<1e-9;return [['Better value',same?'Both the same':a<b?'Item A':'Item B'],['Item A per 100',money(a)],['Item B per 100',money(b)],['You save per 100',money(Math.abs(a-b))]]"),
    ("recipe-scaler-calculator", "Recipe Scaler Calculator",
     "Free recipe scaler: change a recipe from one number of servings to another and get every ingredient amount recalculated for you.",
     "Scale a recipe up or down.",
     "Each amount is multiplied by new servings ÷ old servings. Start each line with the amount, such as 2, 1.5 or 1/2.",
     [n("have", "Recipe serves", 4), n("want", "You want to serve", 10), a("x", "Ingredients, one per line", "2 cups flour\n1 egg\n1/2 tsp salt")],
     "var f=v.want/v.have,rows=[['Multiply by',num(f,3)]],L=v.x.split(/\\n/).map(function(s){return s.trim()}).filter(Boolean);if(!L.length||L.length>100)return [['Check your list','Enter 1 to 100 ingredients']];L.forEach(function(s,i){var m=s.match(/^(\\d+\\s+\\d+\\/\\d+|\\d+\\/\\d+|\\d*\\.?\\d+)(.*)$/),out=s;if(m){var q=m[1].split(/\\s+/).reduce(function(t,p){var z=p.split('/');return t+(z.length==2?z[0]/z[1]:+p)},0);out=num(q*f,2)+m[2]}rows.push(['Ingredient '+(i+1),out])});return rows"),
    ("cooking-converter-calculator", "Cooking Measurement Converter",
     "Free cooking converter: switch between cups, tablespoons, teaspoons and millilitres, with Australian and US sizes shown side by side.",
     "Cups, spoons and millilitres.",
     "Metric cup 250 mL, US cup 236.59 mL, Australian tablespoon 20 mL, US tablespoon 14.79 mL, teaspoon 5 mL. These are volumes, not weights.",
     [n("x", "Amount", 1), s("from", "Unit", ("cupm", "Metric cup"), ("cupus", "US cup"), ("tbau", "Australian tablespoon"), ("tbus", "US tablespoon"), ("tsp", "Teaspoon"), ("ml", "Millilitre"))],
     "var U={cupm:250,cupus:236.5882365,tbau:20,tbus:14.78676478125,tsp:5,ml:1},m=v.x*U[v.from];return [['Millilitres',num(m)],['Metric cups (250 mL)',num(m/250)],['US cups',num(m/U.cupus)],['Australian tablespoons (20 mL)',num(m/20)],['US tablespoons',num(m/U.tbus)],['Teaspoons (5 mL)',num(m/5)]]"),
    ("oven-temperature-converter", "Oven Temperature Converter",
     "Free oven temperature converter: change Celsius to Fahrenheit, find a fan oven setting and the nearest gas mark for any recipe.",
     "Celsius, Fahrenheit, fan and gas mark.",
     "F = C × 9 ÷ 5 + 32. A fan oven is usually set about 20 °C lower, but follow your oven's manual. Gas mark 1 is about 275 °F and each mark adds 25 °F.",
     [n("x", "Temperature", 180), s("from", "It is in", ("c", "Celsius, conventional oven"), ("f", "Fahrenheit"), ("fan", "Celsius, fan oven"))],
     "var c=v.from=='f'?(v.x-32)*5/9:v.from=='fan'?v.x+20:v.x,f=c*9/5+32,g=Math.round((f-275)/25)+1;return [['Celsius (conventional)',num(c,0)+' °C'],['Fahrenheit',num(f,0)],['Fan oven (about)',num(c-20,0)+' °C'],['Gas mark (nearest)',g<1?'Below 1':g>9?'Above 9':String(g)]]"),
    ("business-days-calculator", "Business Days Calculator",
     "Free business days calculator: count working days between two dates, taking off weekends and any public holidays you list.",
     "Working days between two dates.",
     "Both the start and end date are counted. Saturdays and Sundays are skipped, then the listed holidays that fall on a weekday are taken off.",
     [d("a", "Start date", "2026-12-21"), d("b", "End date", "2026-12-31"), a("off", "Public holidays, one date per line (YYYY-MM-DD)", "2026-12-25\n2026-12-28")],
     "if(isNaN(v.a)||isNaN(v.b))return [['Pick a date','Choose both dates']];if(v.b<v.a)return [['Check your numbers','The end date is before the start date']];var H={},bad=0;v.off.split(/[\\s,;]+/).filter(Boolean).forEach(function(s){var t=Date.parse(s+'T00:00:00Z');if(!/^\\d{4}-\\d\\d-\\d\\d$/.test(s)||isNaN(t))bad++;else H[t]=1});if(bad)return [['Check your list','Write holidays as YYYY-MM-DD']];var k=Math.round((v.b-v.a)/DAY)+1;if(k>40000)return [['Check your numbers','That range is too long']];var w=0,off=0;for(var i=0;i<k;i++){var t=v.a+i*DAY,g=new Date(t).getUTCDay();if(g&&g<6){w++;if(H[t])off++}}return [['Business days',num(w-off,0)],['Weekdays',num(w,0)],['Holidays taken off',num(off,0)],['Calendar days',num(k,0)]]"),
    ("countdown-calculator", "Countdown Calculator",
     "Free countdown calculator: see how many days, weeks and weekends are left until a holiday, wedding, exam or any date you choose.",
     "How long until your date?",
     "It counts whole calendar days from today, or from the start date you pick, to the target date.",
     [d("to", "Count down to", "2027-12-25"), d("on", "Count from (leave empty for today)", "")],
     "if(isNaN(v.to))return [['Pick a date','Choose the date to count to']];var from=isNaN(v.on)?today():v.on,k=Math.round((v.to-from)/DAY);if(k<0)return [['Check your numbers','That date has passed']];var w=0;for(var i=1;i<=Math.min(k,40000);i++){var g=new Date(from+i*DAY).getUTCDay();if(g==6)w++}return [['Days to go',num(k,0)],['Weeks',Math.floor(k/7)+' weeks '+k%7+' days'],['Saturdays to go',num(w,0)],['Target date',date(v.to)]]"),
    ("time-card-calculator", "Time Card Calculator",
     "Free time card calculator: enter each shift with start, finish and break to total your weekly hours and pay before tax.",
     "Add up a week of shifts.",
     "Each line is finish minus start minus the break. A finish earlier than the start counts as running past midnight. Overtime and penalty rates are not applied.",
     [a("x", "One shift per line: day, start, finish, break minutes", "Mon 09:00 17:30 30\nTue 09:00 17:30 30\nWed 09:00 17:30 30"), n("rate", "Hourly pay (optional)", 0)],
     "var L=lines(v.x),total=0,rows=[];if(!L.length||L.length>60)return [['Check your list','Enter 1 to 60 shifts']];var mm=function(x){var m=/^([01]?\\d|2[0-3]):([0-5]\\d)$/.exec(x||'');return m?+m[1]*60+ +m[2]:NaN};for(var i=0;i<L.length;i++){var q=L[i],s=mm(q[1]),e=mm(q[2]),b=+(q[3]||0),k=e-s;if(k<0)k+=1440;if(!(s>=0&&e>=0&&b>=0&&b<=k))return [['Check your list','Line '+(i+1)+' needs a day, two times and a break']];k-=b;total+=k;rows.push([q[0],Math.floor(k/60)+' h '+k%60+' min'])}var head=[['Total hours',Math.floor(total/60)+' h '+total%60+' min'],['As a decimal',num(total/60)]];if(v.rate)head.push(['Total pay before tax',money(total/60*v.rate)]);return head.concat(rows)"),
    ("length-converter", "Length Converter",
     "Free length converter: change metres, centimetres, feet, inches, kilometres and miles, with every unit shown at once.",
     "Every length unit from one value.",
     "Exact definitions are used: 1 inch is 2.54 cm, 1 foot is 0.3048 m and 1 mile is 1.609344 km.",
     [n("x", "Value", 1), s("from", "Unit", ("m", "Metres"), ("cm", "Centimetres"), ("mm", "Millimetres"), ("km", "Kilometres"), ("in", "Inches"), ("ft", "Feet"), ("yd", "Yards"), ("mi", "Miles"))],
     "var U={m:1,cm:0.01,mm:0.001,km:1000,'in':0.0254,ft:0.3048,yd:0.9144,mi:1609.344},m=v.x*U[v.from],f=function(k){return num(m/U[k],5)};return [['Metres',f('m')],['Centimetres',f('cm')],['Millimetres',f('mm')],['Kilometres',f('km')],['Inches',f('in')],['Feet',f('ft')],['Yards',f('yd')],['Miles',f('mi')]]"),
    ("weight-converter", "Weight Converter",
     "Free weight converter: change kilograms, grams, pounds, ounces, stone and tonnes, with every unit shown from a single number.",
     "Every weight unit from one value.",
     "Exact definitions are used: 1 pound is 0.45359237 kg, 1 ounce is one sixteenth of a pound and 1 stone is 14 pounds.",
     [n("x", "Value", 1), s("from", "Unit", ("kg", "Kilograms"), ("g", "Grams"), ("lb", "Pounds"), ("oz", "Ounces"), ("st", "Stone"), ("t", "Tonnes"))],
     "var U={kg:1,g:0.001,lb:0.45359237,oz:0.45359237/16,st:0.45359237*14,t:1000},k=v.x*U[v.from],f=function(u){return num(k/U[u],5)};return [['Kilograms',f('kg')],['Grams',f('g')],['Pounds',f('lb')],['Ounces',f('oz')],['Stone',f('st')],['Tonnes',f('t')]]"),
    ("temperature-converter", "Temperature Converter",
     "Free temperature converter: change between Celsius, Fahrenheit and Kelvin, with all three shown at once and absolute zero checked.",
     "Celsius, Fahrenheit and Kelvin.",
     "F = C × 9 ÷ 5 + 32 and K = C + 273.15. Nothing can be colder than −273.15 °C.",
     [n("x", "Temperature", 100), s("from", "Unit", ("c", "Celsius"), ("f", "Fahrenheit"), ("k", "Kelvin"))],
     "var c=v.from=='f'?(v.x-32)*5/9:v.from=='k'?v.x-273.15:v.x;if(c<-273.15-1e-9)return [['Check your numbers','That is colder than absolute zero']];return [['Celsius',num(c)],['Fahrenheit',num(c*9/5+32)],['Kelvin',num(c+273.15)]]"),
    ("cm-to-feet-converter", "CM to Feet and Inches Converter",
     "Free cm to feet converter: change a height in centimetres into feet and inches, total inches and metres in one step.",
     "Centimetres to feet and inches.",
     "Inches = centimetres ÷ 2.54. Every 12 inches make one foot.",
     [n("cm", "Centimetres", 170)],
     "var t=v.cm/2.54,tenths=Math.round(t*10),ft=Math.floor(tenths/120);return [['Feet and inches',ft+' ft '+num((tenths-ft*120)/10,1)+' in'],['Inches',num(t)],['Metres',num(v.cm/100,3)]]"),
]

DIY = [
    ("flooring-calculator", "Flooring Calculator",
     "Free flooring calculator: enter your room size, pack coverage and waste to see how many boxes of flooring to buy and what they will cost.",
     "How many boxes of flooring to buy.",
     "Area = length × width. Add your waste allowance, divide by the area one box covers and round up to whole boxes.",
     [n("l", "Room length (m)", 5), n("w", "Room width (m)", 4), n("box", "Area one box covers (m²)", 2.2), n("waste", "Waste (%)", 10), n("price", "Price per box (optional)", 0)],
     "var area=v.l*v.w,need=area*(1+v.waste/100),k=Math.ceil(need/v.box-1e-9),rows=[['Boxes to buy',num(k,0)],['Room area',num(area)+' m²'],['Area with waste',num(need)+' m²']];if(v.price>0)rows.push(['Cost',money(k*v.price)]);return rows"),
    ("soil-calculator", "Soil Calculator",
     "Free soil calculator: enter the size and depth of a garden bed to see the soil needed in cubic metres, litres and the number of bags to buy.",
     "Soil needed to fill a garden bed.",
     "Volume = length × width × depth. Bags = volume in litres ÷ litres per bag, rounded up. Loose soil settles, so a little extra helps.",
     [n("l", "Length (m)", 2), n("w", "Width (m)", 1), n("dep", "Depth (cm)", 30), n("bag", "Litres per bag", 25)],
     "var m3=v.l*v.w*v.dep/100;return [['Bags to buy',num(Math.ceil(m3*1000/v.bag-1e-9),0)],['Volume',num(m3,3)+' m³'],['In litres',num(m3*1000,0)+' L']]"),
    ("paver-calculator", "Paver Calculator",
     "Free paver calculator: enter the patio or path size and the paver size to see how many pavers to buy, with extra added for cuts and breakages.",
     "How many pavers a patio or path needs.",
     "Pavers = area ÷ area of one paver, plus your waste percentage, rounded up. Joint gaps are ignored, which leaves a little spare.",
     [n("l", "Area length (m)", 4), n("w", "Area width (m)", 3), n("pl", "Paver length (mm)", 400), n("pw", "Paver width (mm)", 400), n("waste", "Waste (%)", 10)],
     "var area=v.l*v.w,k=Math.ceil(area/(v.pl*v.pw/1e6)*(1+v.waste/100)-1e-9);return [['Pavers to buy',num(k,0)],['Area',num(area)+' m²']]"),
    ("brick-calculator", "Brick Calculator",
     "Free brick calculator: enter wall size, brick size and mortar joint to estimate the number of bricks for a single-skin wall, with waste added.",
     "Bricks for a single-skin wall.",
     "Each brick covers (length + joint) × (height + joint). Wall area less openings is divided by that, waste is added and the result is rounded up. This is a quantity estimate, not a structural design.",
     [n("l", "Wall length (m)", 10), n("h", "Wall height (m)", 2.4), n("open", "Doors and windows (m²)", 0), n("bl", "Brick length (mm)", 230), n("bh", "Brick height (mm)", 76), n("j", "Mortar joint (mm)", 10), n("waste", "Waste (%)", 5)],
     "var area=v.l*v.h-v.open;if(area<=0)return [['Check your numbers','Openings cannot be as big as the wall']];var per=1e6/((v.bl+v.j)*(v.bh+v.j));return [['Bricks to buy',num(Math.ceil(area*per*(1+v.waste/100)-1e-9),0)],['Wall area',num(area)+' m²'],['Bricks per m²',num(per,1)]]"),
    ("decking-calculator", "Decking Calculator",
     "Free decking calculator: enter the deck size, board width, gap and board length to estimate how many decking boards to buy.",
     "Decking boards for a deck surface.",
     "Rows = deck width ÷ (board width + gap), rounded up. Total length = rows × deck length. Boards = total length with waste ÷ one board length, rounded up. Framing is not included.",
     [n("l", "Deck length, along the boards (m)", 4), n("w", "Deck width (m)", 3), n("bw", "Board width (mm)", 90), n("gap", "Gap between boards (mm)", 5), n("bl", "Board length you can buy (m)", 2.4), n("waste", "Waste (%)", 10)],
     "var rows=Math.ceil((v.w*1000+v.gap)/(v.bw+v.gap)-1e-9),lin=rows*v.l,k=Math.ceil(lin*(1+v.waste/100)/v.bl-1e-9);return [['Boards to buy',num(k,0)],['Rows of boards',num(rows,0)],['Total board length',num(lin)+' m']]"),
    ("concrete-calculator", "Concrete Calculator",
     "Free concrete calculator: work out cubic metres and the number of premix bags for a slab, path or footing, with a spare allowance.",
     "Concrete for a slab, path or footing.",
     "Volume is length × width × thickness. Bag yield differs between brands, so use the litres printed on the bag.",
     [n("l", "Length (m)", 3), n("w", "Width (m)", 2), n("th", "Thickness (cm)", 10), n("y", "One bag makes (litres)", 10), n("spare", "Spare (%)", 10)],
     "var m3=v.l*v.w*v.th/100*(1+v.spare/100);return [['Concrete needed',num(m3,3)+' m³'],['Premix bags',String(Math.ceil(m3*1000/v.y))]]"),
    ("square-footage-calculator", "Square Footage Calculator",
     "Free square footage calculator: enter length and width in feet or metres to get square feet, square metres and the cost of covering it.",
     "Floor area in square feet and metres.",
     "Area = length × width. One square metre is about 10.764 square feet. For an L-shaped room, work out each rectangle and add them.",
     [s("u", "Measure in", ("ft", "Feet"), ("m", "Metres")), n("l", "Length", 12), n("w", "Width", 10), n("price", "Price per square unit (optional)", 0)],
     "if(v.l<=0||v.w<=0||v.price<0)return [['Check your numbers','Length and width must be more than zero']];var area=v.l*v.w,ft=v.u=='ft'?area:area/0.09290304,sq=v.u=='m'?area:area*0.09290304,rows=[['Square feet',num(ft)],['Square metres',num(sq)]];if(v.price>0)rows.push(['Cost',money(area*v.price)]);return rows"),
    ("tile-calculator", "Tile Calculator",
     "Free tile calculator: enter the area size and tile size to see how many tiles to buy, with spare added for cuts and breakages.",
     "How many tiles to buy.",
     "Tiles = area ÷ area of one tile, plus your spare percentage, rounded up. Grout gaps are ignored, which leaves a little extra.",
     [n("l", "Area length (m)", 4), n("w", "Area width (m)", 3), n("tl", "Tile length (cm)", 60), n("tw", "Tile width (cm)", 30), n("spare", "Spare (%)", 10), n("box", "Tiles in a box (optional)", 0)],
     "if(v.l<=0||v.w<=0||v.tl<=0||v.tw<=0||v.spare<0)return [['Check your numbers','Sizes must be more than zero']];var area=v.l*v.w,k=Math.ceil(area/(v.tl*v.tw/10000)*(1+v.spare/100)-1e-9),rows=[['Tiles to buy',num(k,0)],['Area',num(area)+' m²']];if(v.box>0)rows.push(['Boxes',num(Math.ceil(k/v.box),0)]);return rows"),
    ("mulch-calculator", "Mulch Calculator",
     "Free mulch calculator: enter your garden bed size and depth to see the mulch needed in cubic metres, litres and number of bags.",
     "Mulch needed for a garden bed.",
     "Volume = length × width × depth. Bags = volume in litres ÷ litres per bag, rounded up.",
     [n("l", "Length (m)", 5), n("w", "Width (m)", 2), n("dep", "Depth (cm)", 7.5), n("bag", "Litres per bag", 50)],
     "if(v.l<=0||v.w<=0||v.dep<=0||v.bag<=0)return [['Check your numbers','All boxes must be more than zero']];var m3=v.l*v.w*v.dep/100;return [['Bags to buy',num(Math.ceil(m3*1000/v.bag-1e-9),0)],['Volume',num(m3,3)+' m³'],['In litres',num(m3*1000,0)+' L']]"),
    ("gravel-calculator", "Gravel Calculator",
     "Free gravel calculator: enter length, width and depth to estimate the gravel needed in cubic metres and tonnes for a path or drive.",
     "Gravel for a path or driveway.",
     "Volume = length × width × depth. Tonnes = volume × density. Density depends on the stone and moisture, so use your supplier's figure.",
     [n("l", "Length (m)", 10), n("w", "Width (m)", 1), n("dep", "Depth (cm)", 5), n("den", "Density (tonnes per m³)", 1.6)],
     "if(v.l<=0||v.w<=0||v.dep<=0||v.den<=0)return [['Check your numbers','All boxes must be more than zero']];var m3=v.l*v.w*v.dep/100;return [['Gravel needed',num(m3*v.den)+' tonnes'],['Volume',num(m3,3)+' m³']]"),
]


GROUPS = [("money", "Money calculators", MONEY), ("health", "Health and fitness calculators", HEALTH),
          ("maths", "Maths calculators", MATHS), ("everyday", "Everyday calculators", EVERYDAY),
          ("diy", "Home and DIY calculators", DIY)]

HEALTH_NOTE = "This is a general estimate, not medical advice. Speak to a health professional about your own situation."
# What each number box accepts. Every box is "0 or more" unless it is listed here.
ANY = {}                                  # negative numbers make sense
MORE = {"gt": 0}                          # must be above zero
RATE = {"min": 0, "max": 100}
RETURN = {"min": -99, "max": 100}         # prices and investments can fall
YEARS = {"gt": 0, "max": 100}
MONTHS = {"gt": 0, "max": 1200, "int": True}
ADULT = {"min": 18, "max": 120}
WHOLE = {"int": True}
LIMITS = {
    "extra-repayment-calculator": {"amt": MORE, "rate": RATE, "years": YEARS},
    "mortgage-payoff-calculator": {"bal": MORE, "rate": RATE, "years": YEARS},
    "refinance-calculator": {"bal": MORE, "years": YEARS, "old": RATE, "new": RATE},
    "budget-calculator": {"inc": MORE},
    "freelance-rate-calculator": {"off": {"min": 0, "max": 51}, "hrs": {"gt": 0, "max": 100}},
    "waist-to-height-ratio-calculator": {"waist": MORE, "h": MORE},
    "one-rep-max-calculator": {"w": MORE, "reps": {"min": 1, "max": 12, "int": True}},
    "steps-to-distance-calculator": {"stride": MORE},
    "recipe-scaler-calculator": {"have": MORE, "want": MORE},
    "oven-temperature-converter": {"x": {"min": 0, "max": 600}},
    "temperature-converter": {"x": ANY},
    "cm-to-feet-converter": {"cm": MORE},
    "flooring-calculator": {"l": MORE, "w": MORE, "box": MORE, "waste": RATE},
    "soil-calculator": {"l": MORE, "w": MORE, "dep": MORE, "bag": MORE},
    "paver-calculator": {"l": MORE, "w": MORE, "pl": MORE, "pw": MORE, "waste": RATE},
    "brick-calculator": {"l": MORE, "h": MORE, "bl": MORE, "bh": MORE, "waste": RATE},
    "decking-calculator": {"l": MORE, "w": MORE, "bw": MORE, "bl": MORE, "waste": RATE},
    "circle-calculator": {"x": MORE},
    "pythagorean-theorem-calculator": {"x": MORE, "y": MORE},
    "quadratic-formula-calculator": {"a": ANY, "b": ANY, "c": ANY},
    "gst-calculator": {"rate": RATE},
    "electricity-cost-calculator": {"h": {"min": 0, "max": 24}, "days": {"min": 0, "max": 3660}},
    "ohms-law-calculator": {"x": MORE, "y": MORE},
    "fuel-consumption-calculator": {"dist": MORE, "fuel": MORE},
    "ev-charging-cost-calculator": {"size": MORE, "from": {"min": 0, "max": 100}, "to": {"min": 0, "max": 100}, "loss": {"min": 0, "max": 50}},
    "unit-price-calculator": {"q1": MORE, "q2": MORE},
    "mortgage-calculator": {"price": MORE, "rate": RATE, "years": YEARS},
    "loan-calculator": {"amt": MORE, "rate": RATE, "m": MONTHS},
    "auto-loan-calculator": {"price": MORE, "tax": RATE, "rate": RATE, "m": MONTHS},
    "interest-calculator": {"rate": RATE, "years": {"min": 0, "max": 100}},
    "payment-calculator": {"amt": MORE, "rate": RATE, "pay": MORE},
    "retirement-calculator": {"age": {"min": 0, "max": 120}, "ret": {"min": 0, "max": 120}, "rate": RETURN, "last": YEARS},
    "amortization-calculator": {"amt": MORE, "rate": RATE, "years": YEARS},
    "investment-calculator": {"rate": RETURN, "years": YEARS},
    "inflation-calculator": {"rate": RETURN, "years": {"min": 0, "max": 200}},
    "finance-calculator": {"rate": RETURN, "k": {"min": 0, "max": 10000, "int": True}},
    "compound-interest-calculator": {"rate": RATE, "years": {"min": 0, "max": 100}},
    "salary-calculator": {"amt": {"min": 0}, "hw": {"gt": 0, "max": 168}, "dw": {"gt": 0, "max": 7}},
    "interest-rate-calculator": {"amt": MORE, "pay": MORE, "m": MONTHS},
    "sales-tax-calculator": {"rate": RATE},
    "savings-calculator": {"rate": RATE, "years": YEARS},
    "credit-card-payoff-calculator": {"bal": MORE, "rate": RATE, "m": MONTHS},
    "body-fat-calculator": {"h": MORE, "neck": MORE, "waist": MORE, "hip": MORE},
    "bmr-calculator": {"age": ADULT, "h": MORE, "w": MORE},
    "ideal-weight-calculator": {"h": MORE},
    "pace-calculator": {"km": MORE},
    "pregnancy-calculator": {"cyc": {"min": 21, "max": 45}},
    "tdee-calculator": {"age": {"min": 0, "max": 120}, "h": MORE, "w": MORE},
    "protein-calculator": {"w": MORE},
    "calories-burned-calculator": {"w": MORE},
    "fraction-calculator": {k: WHOLE for k in "abcd"},
    "percentage-calculator": {"a": ANY, "b": ANY},
    "random-number-generator": {"lo": {"min": -1e9, "max": 1e9}, "hi": {"min": -1e9, "max": 1e9}, "k": {"min": 1, "max": 1000}},
    "triangle-calculator": {k: MORE for k in "abc"},
    "date-calculator": {"add": {"min": -100000, "max": 100000, "int": True}},
    "password-generator": {"k": MORE},
    "concrete-calculator": {"l": MORE, "w": MORE, "th": MORE, "y": MORE},
    "subnet-calculator": {"p": {"min": 0, "max": 32, "int": True}},
    "conversion-calculator": {"x": ANY},
    "rounding-calculator": {"x": ANY},
}


def rules(slug, field):
    return LIMITS.get(slug, {}).get(field, {"min": 0})


NOTE = "Results are estimates for planning. Check important figures with the provider or a professional."

SCI_KEYS = ["7", "8", "9", "/", "(", "4", "5", "6", "*", ")", "1", "2", "3", "-", "^", "0", ".", "pi", "+", "!",
            "sin(", "cos(", "tan(", "sqrt(", "e", "log(", "ln(", "back", "clear"]

STYLE = """<style>.tool{margin:1.4rem 0;padding:1.2rem;border:1px solid var(--line);border-radius:16px;background:var(--panel);display:grid;gap:.9rem;grid-template-columns:repeat(auto-fit,minmax(200px,1fr))}
.tool label{display:grid;gap:.3rem;font-size:.85rem;color:var(--muted);align-content:start}.tool input,.tool select,.tool textarea{width:100%;font:inherit;color:var(--ink);background:#05070c;border:1px solid var(--line);border-radius:10px;padding:.6rem .7rem;min-height:2.8rem;color-scheme:dark}
.tool [hidden]{display:none!important}.tool label.wide,.tool .keys,.tool .again{grid-column:1/-1}.tool label.ck{display:flex;gap:.6rem;align-items:center}.tool label.ck input{width:1.2rem;min-height:1.2rem}
.keys{display:grid;grid-template-columns:repeat(5,1fr);gap:.4rem}.keys button,.again button{font:600 1rem Archivo,sans-serif;min-height:2.8rem;border-radius:10px;border:1px solid var(--line);background:#05070c;color:var(--ink);cursor:pointer}
.out{margin:0 0 1.4rem;border-left:3px solid var(--gold);background:rgba(212,175,55,.07);border-radius:0 12px 12px 0;padding:.4rem 1.2rem}.out div{display:flex;flex-wrap:wrap;justify-content:space-between;gap:.2rem 1rem;padding:.55rem 0;border-bottom:1px solid var(--line)}
.out div:last-child{border:0}.out dt{color:var(--muted)}.out dd{margin:0;font-weight:600;overflow-wrap:anywhere;text-align:right}.out div:first-child dd{font:600 1.7rem "Cormorant Garamond",Georgia,serif;color:var(--gold-hi)}
.chips{display:flex;flex-wrap:wrap;gap:.5rem;margin:1rem 0}.chips a{display:inline-flex;align-items:center;min-height:44px;padding:0 1rem;border:1px solid var(--line);border-radius:999px;text-decoration:none;color:var(--ink);background:var(--panel)}.chips a:hover{border-color:var(--gold)}
.savebar{display:flex;flex-wrap:wrap;gap:.5rem;margin:-.6rem 0 1.4rem}.savebar button{font:600 .9rem Archivo,sans-serif;min-height:2.6rem;padding:0 1rem;border-radius:10px;border:1px solid var(--line);background:#05070c;color:var(--ink);cursor:pointer}.savebar button:hover{border-color:var(--gold)}
.guide h2{margin-top:2rem}.guide ol.how{padding-left:1.2rem}.guide ol.how li{margin:.4rem 0}.exwrap{display:grid;gap:1rem;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));margin:1rem 0}table.ex{width:100%;border-collapse:collapse;font-size:.92rem}table.ex caption{text-align:left;font-weight:600;color:var(--gold-hi);padding:.3rem 0}table.ex th,table.ex td{text-align:left;padding:.45rem .5rem;border-bottom:1px solid var(--line);vertical-align:top;overflow-wrap:anywhere}table.ex th{color:var(--muted);font-weight:400}
@media print{header.top,footer,.savebar,.tool,.list,.btn,.bar,.skip{display:none!important}body{background:#fff!important;color:#000!important}.out{border-color:#000;background:none}.out dt,.out dd{color:#000!important}}
.cgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:.8rem;margin:.8rem 0 1.6rem}.cg{display:grid;gap:.25rem;padding:.9rem 1rem;border:1px solid var(--line);border-radius:14px;background:var(--panel);text-decoration:none;color:var(--ink);align-content:start}.cg b{font:600 1.1rem/1.25 "Cormorant Garamond",Georgia,serif;color:var(--gold-hi)}.cg span{font-size:.85rem;color:var(--muted)}.cg:hover{border-color:var(--gold)}
.list{columns:2 240px;padding-left:1.1rem}.list li{margin:.25rem 0;break-inside:avoid}</style>"""


BMI_CTA = ('<p><a class="btn" href="../#bodycheck">Open the BMI Calculator</a></p>'
           '<p class="muted">Our BMI Calculator is on the home page: slide your height and weight and watch your BMI move, then carry on to your daily calories.</p>')
NAMES = {x[0]: x[1] for _, _, items in GROUPS for x in items}
GUIDES = calcguides.load()


def slugs():
    return [x[0] for _, _, items in GROUPS for x in items]


HOME_BMI = "../#bodycheck"  # the animated BMI calculator on the home page is the main BMI tool


def _href(prefix, slug):
    return HOME_BMI if slug == "bmi-calculator" else f"{prefix}{slug}.html"


def directory(prefix="", cards=False):
    """The list of every calculator, grouped. `prefix` leads from the page to /calculators/. `cards` shows a card grid."""
    out = STYLE
    for key, name, items in GROUPS:
        if cards:
            links = [f'<a class="cg" href="{_href(prefix, x[0])}"><b>{html.escape(x[1])}</b><span>{html.escape(x[3])}</span></a>' for x in items]
            if key == "health":
                links.insert(1, '<a class="cg" href="../wellness/calorie-calculator.html"><b>Calorie Calculator</b><span>Daily calories, TDEE, protein and macros.</span></a>')
            out += f'<h2 id="{key}">{name} ({len(links)})</h2><div class="cgrid">{"".join(links)}</div>'
            continue
        links = [f'<li><a href="{_href(prefix, x[0])}">{html.escape(x[1])}</a></li>' for x in items]
        if key == "health":
            links.insert(1, '<li><a href="../wellness/calorie-calculator.html">Calorie Calculator</a></li>')
        out += f'<h2 id="{key}">{name}</h2><ul class="list">{"".join(links)}</ul>'
    return out


def _rules(slug, i):
    return "".join(f" data-{k}" if v is True else f' data-{k}="{v}"' for k, v in rules(slug, i).items())


def _field(f, switched=False, slug=""):
    i, label, kind, value = f
    q = MEASURE.get(i) if switched else None
    if q:
        box = f'<input type="number" id="{i}" data-q="{q}" value="{value}" step="any" inputmode="decimal"{_rules(slug, i)}>'
        out = f'<label{" data-metric" if q == "height" else ""}>{html.escape(label)}{box}</label>'
        if q == "height":
            out += ''.join(f'<label data-imperial hidden>{t}<input type="number" id="{x}" value="{v}" step="any" inputmode="decimal" data-min="0"></label>'
                           for x, t, v in (("ft", "Height (feet)", 5), ("inch", "Height (inches)", 7)))
        return out
    if kind == "check":
        return f'<label class="ck"><input type="checkbox" id="{i}"{" checked" if value else ""}>{html.escape(label)}</label>'
    if kind == "select":
        ctl = f'<select id="{i}">' + "".join(f'<option value="{html.escape(v)}">{html.escape(x)}</option>' for v, x in value) + "</select>"
    elif kind == "area":
        ctl = f'<textarea id="{i}" rows="5">{html.escape(value)}</textarea>'
    else:
        extra = ' step="any" inputmode="decimal"' + _rules(slug, i) if kind == "number" else ""
        ctl = f'<input type="{kind}" id="{i}" value="{html.escape(str(value))}"{extra}>'
    return f'<label{" class=wide" if kind == "area" else ""}>{html.escape(label)}{ctl}</label>'


def write(site):
    out = os.path.join(ROOT, "calculators")
    os.makedirs(out, exist_ok=True)
    for key, group, items in GROUPS:
        for slug, name, desc, what, how, fields, code in items:
            url = f"{site}/calculators/{slug}.html"
            keys = ""
            if slug == "scientific-calculator":
                keys = '<div class="keys">' + "".join(f'<button type="button" data-k="{k}">{k}</button>' for k in SCI_KEYS) + "</div>"
            if slug in ("password-generator", "random-number-generator"):
                keys = '<div class="again"><button type="button" data-k="again">Make a new one</button></div>'
            others = "".join(f'<li><a href="{"../#bodycheck" if x[0] == "bmi-calculator" else x[0] + ".html"}">{html.escape(x[1])}</a></li>' for x in items if x[0] != slug)
            gd = GUIDES.get(slug)
            guide_html, faq_ld = calcguides.render(gd, NAMES, name, NOTE) if gd else ("", None)
            lead = html.escape(what) + (f" {html.escape(gd['kws'][0][0].upper() + gd['kws'][0][1:])}: free, private and instant." if gd else "")
            body = (STYLE + f'<p class="crumbs"><a href="../">Home</a> › <a href="./">Calculators</a> › {html.escape(name)}</p>'
                    f'<p class="k">{group}</p><h1>{html.escape(name)}</h1><p>{lead}</p>'
                    + (BMI_CTA if slug == "bmi-calculator" else
                       f'<form class="tool" id="calc" onsubmit="return false">{"".join(_field(f, slug in SWITCHED, slug) for f in fields)}{keys}<div class="again"><button type="reset">Reset</button></div></form>'
                       '<noscript><p>Please turn on JavaScript to use this calculator.</p></noscript>'
                       '<dl class="out" id="out" aria-live="polite"></dl>'
                       '<div class="savebar" id="savebar" role="group" aria-label="Save your result"><button type="button" data-save="txt">Save as text file</button>'
                       '<button type="button" data-save="png">Save as picture</button><button type="button" data-save="csv">Download CSV</button><button type="button" data-save="print">Print or save as PDF</button>'
                       '<button type="button" data-save="copy">Copy result</button></div>') +
                    f'<h2>How it works</h2><p>{html.escape(how)}</p><p class="muted">{HEALTH_NOTE if key == "health" else NOTE}</p>'
                    f'{guide_html}'
                    f'<h2>More {group.lower()}</h2><ul class="list">{others}</ul><p><a class="btn" href="./">All calculators</a></p>'
                    + ("" if slug == "bmi-calculator" else f'<script src="../assets/toolbox.js?v=3"></script><script>tool(function(v){{{code}}})</script>'))
            ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": name, "url": url, "description": desc,
                   "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0"}},
                  {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                      {"@type": "ListItem", "position": 1, "name": "Elegant Life", "item": site + "/"},
                      {"@type": "ListItem", "position": 2, "name": "Calculators", "item": site + "/calculators/"},
                      {"@type": "ListItem", "position": 3, "name": name, "item": url}]}]
            if faq_ld:
                ld.append(faq_ld)
            title = gd["title"] if gd else f"{name} | Elegant Life"
            if gd:
                desc_ = gd["desc"]
                ld[0]["description"] = desc_
            if len(title) > 60 and title.endswith(" | Elegant Life"):
                title = title[:-len(" | Elegant Life")]
            doc = guides.page(title, gd["desc"] if gd else desc, url, body, ld, prefix="../")
            open(os.path.join(out, slug + ".html"), "w", encoding="utf-8").write(doc)
    print("wrote", len(slugs()), "calculators")
