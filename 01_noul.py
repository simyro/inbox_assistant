from decision import ask

messages = [
    "My package says delivered but its not at my door.",
    "I cant log in, it keeps saying my password is wrong.",
    "Why was I charged 49€ when my plan is 29€?",
    "I did not want to pay for the subscription",
]
question = {
    "is_refund": {
        "type": "noul",
        "instructions": "Is the customer asking for a refund?",
        "criteria": {
            "true": "They want money back.",
            "false": "They want something else.",
        },
    }
}

for message in messages:
    result = ask(message, question)
    answer = result["is_refund"]["noul"]
    
    print(f"\nChance the custommer wants a refund: {answer:.0%}")


    if answer > 0.5:
        print("-> Refund message")
    else:
        print("-> Normal message")