from decision import ask


questions = {
    "team": {
        "type": "choice",
        "instructions": "Which team should handle this ticket?",
        "criteria": {
            "billing": "Charges, refunds, invoices, plans",
            "tech": "Bugs, crashes, login problems",
            "shipping": "Deliveries and tracking",
            "sales": "Questions from people thinking about buying"
        },
    },
    "wants_refund": {
        "type": "noul",
        "instructions": "Is the custommer asking for their money back?",
        "criteria": {
            "true": "They ask for a refund",
            "false": "They dont"
        },
    },
    "urgency": {
        "type": "score",
        "instructions": "How urgent is this ticket?",
        "criteria": [
            "Not urgent: a general message.",
            "Normal: a real problem, but it can wait a day.",
            "Urgent: the situation needs immediate action."
        ],
    },
}

if __name__ == "__main__":
    print("Support Assistant - ctrl+c to quit")
    try:
        while True:
            message = input("> ")
            
            if not message:
                continue

            answers = ask(message, questions)
    
            team = answers["team"]["choice"]
            confidence = answers["team"]["confidence"]
            wants_refund = answers["wants_refund"]["noul"] 
            urgency = answers["urgency"]["score"]

            if confidence < 0.6:
                action = "Not sure, send to worker"
            elif urgency > 1.75:
                action = f"URGENT: page the {team} on-call"
            elif wants_refund > 0.5:
                action = "Add to the refund queue"
            else:
                action = f"Normal queue for {team}"
        
            print(f"    -> team={team} ({confidence:.0%}), refund={wants_refund}, urgency={urgency:.2f}")
            print(f"    -> {action}")
    except (EOFError, KeyboardInterrupt):
        print("\nbye!")
