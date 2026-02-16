import json
import random

OUTPUT_FILE = "alpaca_bfsi_data.json"
TARGET_COUNT = 200

loan_types = ["Personal Loan", "Home Loan", "Car Loan", "Education Loan", "Gold Loan"]
salaries = ["15k", "25k", "50000", "1 lakh", "80000"]

intents = [
    {
        "instruction": "Check loan eligibility",
        "patterns": [
            "What is the minimum salary for a {loan_type}?",
            "Am I eligible for a {loan_type} with a salary of {salary}?",
            "eligibility criteria for {loan_type}",
            "How much do I need to earn to get a {loan_type}?"
        ],
        "response_template": "To be eligible for a {loan_type}, you generally need a minimum monthly net income of 25,000 (metro) or 20,000 (non-metro)."
    },
    {
        "instruction": "Check interest rates",
        "patterns": [
            "What is the current interest rate for {loan_type}?",
            "interest rate for {loan_type}",
            "Tell me the rates for {loan_type}",
            "how much interest do you charge on {loan_type}?"
        ],
        "response_template": "The current interest rate for a {loan_type} starts at {rate}% per annum for salaried individuals and {rate_self}% for self-employed applicants."
    },
    {
        "instruction": "EMI & Repayment",
        "patterns": [
            "What happens if I miss my EMI for {loan_type}?",
            "penalty for late EMI payment on {loan_type}",
            "charges for missed payment",
            "I bounced my check for {loan_type}, what is the charge?"
        ],
        "response_template": "A missed EMI payment attracts a late fee of 500 plus applicable taxes. It may also negatively impact your credit score."
    },
    {
        "instruction": "General Inquiry",
        "patterns": [
            "customer care number for {loan_type}",
            "how do i contact support?",
            "helpline for {loan_type} issues",
            "I want to speak to an agent about {loan_type}"
        ],
        "response_template": "You can reach our 24/7 customer support at 1800-123-4567."
    }
]

rates = {
    "Personal Loan": ("10.5", "11.5"),
    "Home Loan": ("8.5", "9.0"), 
    "Car Loan": ("9.25", "10.0"), 
    "Education Loan": ("10.0", "11.0"), 
    "Gold Loan": ("7.5", "8.5")
}

all_combinations = []

for intent in intents:
    for loan in loan_types:
        for salary in salaries:
            for pattern in intent['patterns']:
                input_text = pattern.format(loan_type=loan, salary=salary)
                
                if "{rate}" in intent['response_template']:
                    r_salaried, r_self = rates.get(loan, ("10", "12"))
                    output_text = intent['response_template'].format(loan_type=loan, rate=r_salaried, rate_self=r_self)
                else:
                    output_text = intent['response_template'].format(loan_type=loan)
                
                entry = {
                    "instruction": intent['instruction'],
                    "input": input_text,
                    "output": output_text
                }
                all_combinations.append(entry)

random.shuffle(all_combinations)
final_dataset = all_combinations[:TARGET_COUNT]

with open(OUTPUT_FILE, "w") as f:
    json.dump(final_dataset, f, indent=4)