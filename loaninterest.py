def calculate_emi(principal, annual_rate, years):
   
    monthly_rate = (annual_rate / 12) / 100
    months = years * 12


    emi = (principal * monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)
    total_payment = emi * months
    total_interest = total_payment - principal

    return round(emi, 2), round(total_payment, 2), round(total_interest, 2)



loan_amount = float(input("Enter loan amount (₹): "))
roi = float(input("Enter annual interest rate (%): "))
tenure_years = int(input("Enter tenure (in years): "))


emi, total, interest = calculate_emi(loan_amount, roi, tenure_years)

print("\n---- Loan EMI Details ----")
print(f"Loan Amount: ₹{loan_amount}")
print(f"Rate of Interest: {roi}%")
print(f"Tenure: {tenure_years} years")
print(f"Monthly EMI: ₹{emi}")
print(f"Total Payment: ₹{total}")
print(f"Total Interest Paid: ₹{interest}")