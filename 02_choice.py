from decision import ask

messages = [
    "My package says delivered but its not at my door.",
    "I cant log in, it keeps saying my password is wrong.",
    "Why was I charged 49€ when my plan is 29€?",
    "What products do you offer for students?",
]
question = {
    "team": {
        "type": "choice",
        "instructions": "Which team should handle this customer message?",
        "criteria": {
            "shipping": "Deliveries, tracking, lost or late packages",
            "tech": "Login problems, bugs, the app not working",
            "billing": "Charges, refunds, invoices, plans",
            "sales": "Product questions before someone buys",
        },
    }
}

for message in messages:
    answers = ask(message, question)
    team = answers["team"]
    print(f"{message}\n -> {team['choice']} ({team['confidence']:.0%} confident)\n")
