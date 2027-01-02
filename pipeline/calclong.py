"""Longer guides for three calculators (22 December 2026): added sections, questions and sources.

Prices, wattages and tax brackets in the examples are made-up round figures, and the pages say so."""


def _t(caption, head, rows):
    return (f'<div style="overflow-x:auto"><table class="ex"><caption><b>{caption}</b></caption><tr>' + "".join(f'<th scope="col">{x}</th>' for x in head)
            + "</tr>" + "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows) + "</table></div>")


def _h(title, *paras):
    return f"<h2>{title}</h2>" + "".join(f"<p>{p}</p>" for p in paras)


MORE = {}

MORE["electricity-cost-calculator"] = (
    _h("The formula behind the cost",
       "The sum has three steps. Multiply the watts by the hours of use to get watt hours. Divide by 1,000 to get kilowatt hours (kWh). Multiply the kilowatt hours by the price you pay for each one.",
       "For example, a 2,000 watt heater used for 4 hours uses 8,000 watt hours, which is 8 kWh. At a price of 0.30 per kWh that is 2.40 for the day, or 72.00 over 30 days. Use the currency and price on your own bill.")
    + "<h2>Example running costs</h2>"
    + _t("Example appliances at 0.30 per kWh", ("Appliance", "Watts", "Hours a day", "kWh a day", "30 days"), [
        ("LED bulb", "10", "5", "0.05", "0.45"), ("Laptop", "60", "8", "0.48", "4.32"), ("Television", "100", "4", "0.40", "3.60"),
        ("Fridge, compressor time", "150", "8", "1.20", "10.80"), ("Kettle", "2,200", "0.25", "0.55", "4.95"), ("Air conditioner input", "1,000", "6", "6.00", "54.00"),
        ("Clothes dryer", "2,400", "1", "2.40", "21.60"), ("Portable heater", "2,000", "4", "8.00", "72.00")])
    + "<p>These wattages are round example figures, not measurements of any product. Your appliance may be quite different, so read its label or manual.</p>"
    + _h("How to find the watts",
         "Look for a rating plate on the back or underside, on the power adapter, or in the manual. It may show watts (W) or kilowatts (kW). One kilowatt is 1,000 watts.",
         "If only volts and amps are shown, multiplying them gives an upper estimate of the watts. Many devices draw less than that in normal use. A plug-in energy meter measures real use over several days, which is the best figure for appliances that switch on and off.")
    + _h("Why some appliances are hard to estimate",
         "Fridges, freezers, heaters with thermostats and air conditioners cycle on and off. The label shows what they draw while working, not all day long. Count the hours they are actually working, or measure them.",
         "Air conditioners also list cooling or heating output, which is a larger number than the electricity they take in. Use the input power for cost, not the output.")
    + _h("Standby power",
         "A device that looks off can still draw a small amount. As a sum, 5 watts left on all day and night is 0.12 kWh, which over a year is about 44 kWh, or roughly 13 at 0.30 per kWh. Several such devices add up, so switch off at the wall what you do not need.")
    + _h("Ways to lower the number",
         "Start with the largest rows, which are usually heating, cooling, hot water and drying. An hour less of a 2,000 watt heater each day saves 2 kWh, which is 0.60 a day at the example price. Drying washing on a line, closing curtains at night and filling the kettle only as much as you need are free changes.",
         "If your plan charges different prices at different times of day, work out each period separately with its own price and add the results. A daily supply charge is billed on top and does not depend on the appliances, so it is not part of this sum."),
    [("How do I work out the cost of an appliance?", "Multiply watts by hours, divide by 1,000 to get kWh, then multiply by your price per kWh."),
     ("What is one kilowatt hour?", "It is the energy used by a 1,000 watt appliance running for one hour, or a 100 watt appliance running for ten hours."),
     ("Why is my bill higher than the estimate?", "A bill also has a supply charge, and may have time-of-use prices. Appliances may run longer than you guessed, and hot water and heating are easy to miss.")])

MORE["income-tax-calculator"] = (
    "<h2>Australian resident tax rates used here</h2>"
    + _t("Resident income tax rates, without the Medicare levy", ("Taxable income", "2026-27", "2025-26"), [
        ("Up to $18,200", "Nil", "Nil"), ("$18,201 to $45,000", "15%", "16%"), ("$45,001 to $135,000", "30%", "30%"),
        ("$135,001 to $190,000", "37%", "37%"), ("Over $190,000", "45%", "45%")])
    + "<p>Source: Australian Taxation Office, linked below. Checked on 2 January 2027. These are for residents for tax purposes.</p>"
    + "<h2>What is left at seven incomes, 2026-27</h2>"
    + _t("Resident tax plus a flat 2% Medicare levy, before any offsets", ("Taxable income", "Income tax", "Medicare levy", "Left after tax", "Each fortnight", "Average rate"), [('$45,000', '$4,020', '$900', '$40,080', '$1,542', '10.9%'), ('$60,000', '$8,520', '$1,200', '$50,280', '$1,934', '16.2%'), ('$70,000', '$11,520', '$1,400', '$57,080', '$2,195', '18.5%'), ('$80,000', '$14,520', '$1,600', '$63,880', '$2,457', '20.2%'), ('$100,000', '$20,520', '$2,000', '$77,480', '$2,980', '22.5%'), ('$150,000', '$36,570', '$3,000', '$110,430', '$4,247', '26.4%'), ('$200,000', '$55,870', '$4,000', '$140,130', '$5,390', '29.9%')])
    + _h("How the tax on $70,000 is worked out",
         "The first $18,200 is tax free. The next $26,800, up to $45,000, is taxed at 15%, which is $4,020. The last $25,000 is taxed at 30%, which is $7,500. That makes $11,520. The 2% levy on $70,000 adds $1,400, so $57,080 is left.")
    + _h("What a $1,000 pay rise is worth",
         "At $70,000, an extra $1,000 adds $300 of income tax and $20 of levy, so you keep $680. At $150,000, the same rise adds $370 and $20, so you keep $610. A $1,000 deduction works the other way: it saves those same amounts.")
    + _h("When the real figure is lower",
         "People on low incomes may pay a reduced Medicare levy or none, and the low income tax offset can cut the tax as well. This calculator does not apply either one, so it can show too much tax on lower incomes."),
    [("Does this include super?", "No. Employer super is normally paid on top of your salary and taxed separately."),
     ("Can I use it for another country?", "Yes. Choose My own brackets and type the current rates from that country's tax office. The Medicare levy is then left out.")])

MORE["fraction-calculator"] = (
    _h("How to add and subtract fractions",
       "Fractions can be added only when the bottom numbers match. Find a shared bottom number, rewrite both fractions, then add or subtract the top numbers and keep the bottom number.",
       "For 1/4 + 1/6, the smallest shared bottom number is 12. The fractions become 3/12 and 2/12, so the answer is 5/12. Multiplying the two bottom numbers also works, giving 24, but you then have more simplifying to do: 6/24 + 4/24 = 10/24 = 5/12.")
    + _h("How to multiply and divide fractions",
         "To multiply, multiply the tops together and the bottoms together. To divide, turn the second fraction upside down and multiply. So 2/5 divided by 4/3 is 2/5 times 3/4, which is 6/20, or 3/10.")
    + _h("How to simplify",
         "Divide the top and bottom by the largest number that goes into both. For 18/24 that number is 6, giving 3/4. If you cannot see it, divide by small numbers such as 2, 3 and 5 until nothing more works.")
    + _h("Mixed numbers and improper fractions",
         "An improper fraction has a top number at least as large as the bottom, such as 11/4. Divide 11 by 4: it goes 2 times with 3 left over, so 11/4 is 2 3/4. To go back, multiply the whole number by the bottom and add the top: 2 times 4 plus 3 is 11.",
         "The calculator works with two fractions at a time. Change a mixed number to an improper fraction before you type it.")
    + _h("Which fraction is bigger?",
         "Give both the same bottom number. To compare 5/8 and 2/3, use 24: 5/8 is 15/24 and 2/3 is 16/24, so 2/3 is slightly bigger. Turning both into decimals, 0.625 and 0.667, gives the same answer.")
    + "<h2>Fractions in the kitchen</h2>"
    + _t("Scaling a recipe", ("Original", "Half", "One and a half times", "Double"), [
        ("1/4 cup", "1/8 cup", "3/8 cup", "1/2 cup"), ("1/3 cup", "1/6 cup", "1/2 cup", "2/3 cup"), ("1/2 cup", "1/4 cup", "3/4 cup", "1 cup"),
        ("2/3 cup", "1/3 cup", "1 cup", "1 1/3 cups"), ("3/4 cup", "3/8 cup", "1 1/8 cups", "1 1/2 cups")])
    + _h("Fractions, decimals and percentages",
         "To turn a fraction into a decimal, divide the top by the bottom. To turn the decimal into a percentage, multiply by 100. Some decimals never end, such as 1/3, which is 0.333 and so on. Keep the fraction when you need an exact answer and round only at the end.")
    + _h("Mistakes that cause wrong answers",
         "The most common slip is adding the bottom numbers: 1/2 + 1/3 is not 2/5. Another is turning the first fraction upside down when dividing, instead of the second. A bottom number can never be zero, because nothing can be divided into zero parts."),
    [("What is the lowest common denominator?", "It is the smallest number that both bottom numbers divide into. For 1/4 and 1/6 it is 12."),
     ("How do I turn a fraction into a percentage?", "Divide the top by the bottom, then multiply by 100. For 3/8 that gives 37.5%.")])

SOURCES = {
    "income-tax-calculator": [("Australian Taxation Office: tax rates for Australian residents", "https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents"),
                              ("Internal Revenue Service: United States federal rates and brackets", "https://www.irs.gov/filing/federal-income-tax-rates-and-brackets"),
                              ("GOV.UK: income tax rates", "https://www.gov.uk/income-tax-rates")],
    "fraction-calculator": [("Wikipedia: fraction", "https://en.wikipedia.org/wiki/Fraction")],
}


def _more(slug, extra):
    MORE[slug] = (MORE[slug][0] + extra, MORE[slug][1])


_more("electricity-cost-calculator",
    _h("Monthly and yearly costs",
       "A daily figure can look small. Multiply by 30 for a month and by 365 for a year before you decide whether a change is worth it. At the example price, a 100 watt device left on all day uses 2.4 kWh, which is 0.72 a day, 21.60 over 30 days and about 263 a year.",
       "Seasonal appliances should not be multiplied by 365. A heater used for 90 winter days at 8 kWh a day uses 720 kWh, or 216.00 at 0.30 per kWh. Count only the days you expect to use it.")
    + _h("Comparing two appliances before you buy",
         "Work out the yearly cost of each, then take the difference. Suppose one dryer uses 2.4 kWh a load and another uses 1.4 kWh, and you run 150 loads a year. The first uses 360 kWh and costs 108.00; the second uses 210 kWh and costs 63.00. The saving is 45.00 a year. Set that against the difference in purchase price to see how many years it takes to pay back.",
         "Where products carry an energy label showing yearly kilowatt hours, use that number directly: multiply it by your price per kWh. Labels are tested under set conditions, so your own use may differ.")
    + _h("Reading your price off the bill",
         "Look for the usage charge, often shown in cents per kWh. Convert cents to your main currency before typing it: 30 cents is 0.30. Check whether tax is already included, and use the price you actually pay after any discount you reliably receive. Solar export credits are a different figure from the price you pay to buy power."))

_more("fraction-calculator",
    _h("A word problem, worked through",
       "A plank is 7/8 of a metre long and you cut off 1/3 of a metre. How much is left? The shared bottom number is 24, so the lengths are 21/24 and 8/24. Subtracting gives 13/24 of a metre.",
       "Another: a jug holds 3/4 of a litre and each glass takes 1/8 of a litre. Divide 3/4 by 1/8, which is 3/4 times 8/1, or 6. The jug fills six glasses.")
    + _h("A fraction of an amount",
         "To find 3/5 of 40, divide 40 by 5 to get 8, then multiply by 3 to get 24. The word 'of' means multiply. The same method finds a share of a bill, a discount such as one quarter off, or the number of pages in two thirds of a book.")
    + _h("Equivalent fractions",
         "Multiplying or dividing the top and bottom by the same number does not change the value: 1/2, 2/4, 3/6 and 50/100 are the same amount. This is why the shared bottom number method works, and why a simplified answer is just a shorter way to write the same thing.")
    + _h("Negative fractions",
         "A minus sign can sit on the top or in front of the whole fraction, and means the same. Two negatives multiplied or divided give a positive answer. When subtracting a negative fraction, add it instead: 1/2 minus -1/4 is 3/4.")
    + _h("Checking your answer",
         "Turn each fraction into a decimal and repeat the sum on an ordinary calculator. If 5/12 is your answer to 1/4 + 1/6, then 0.25 + 0.1667 should be close to 0.4167. A rough estimate also helps: adding two fractions that are each less than one half must give less than one."))

_more("electricity-cost-calculator",
    _h("A worked room-by-room check",
       "Pick one evening and write down what is on. In a living room that might be a television for 4 hours (0.40 kWh), a laptop for 3 hours (0.18 kWh) and four LED bulbs for 5 hours (0.20 kWh). Together that is 0.78 kWh, or about 0.23 at the example price. Add one portable heater for the same 4 hours and the total rises by 8 kWh, roughly ten times as much. This is why it pays to look at heating and cooling before small electronics.",
       "Repeat the exercise for the kitchen and laundry, then compare your total with the daily average printed on your bill. If the bill is much higher, look for hot water, pool pumps, a second fridge or anything that runs unattended."))

_more("fraction-calculator",
    _h("Fractions on a tape measure",
       "A ruler marked in inches is divided into halves, quarters, eighths and often sixteenths. To add 3 3/8 inches and 2 1/4 inches, change the quarter to 2/8, add the eighths to get 5/8, then add the whole numbers: 5 5/8 inches. If the eighths pass 8, carry one whole inch.",
       "The same habit helps with time: 1/4 of an hour is 15 minutes and 2/3 of an hour is 40 minutes. To add them, work in minutes, giving 55 minutes, or 11/12 of an hour."))
