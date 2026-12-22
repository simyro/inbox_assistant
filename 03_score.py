from decision import ask
    
messages = [
    "Just wondering if you have a dark mode on the roadmap?",
    "My order is a few days late, any update?",
    "Our whole team is locked out and we have a client demo in 20 minutes!"
]

question = {
    "urgency": {
        "type": "score",
        "instructions": "How urgent is this support ticket?",
        "criteria": [
            "Not urgent: a general message.",
            "Normal: a real problem, but it can wait a day.",
            "Urgent: the situation needs immediate action."
        ],
    }
}

for message in messages:
    answers = ask(message, question)
    urgency = answers["urgency"]

    level = round(urgency["score"])
    label = urgency["legend"][str(level)]

    print(message)
    print(f"->score {urgency['score']:.2f} -> {label} ({urgency['confidence']:.0%} confident)\n")