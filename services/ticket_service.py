import random
import json

def create_ticket(order_id, issue):

    ticket_id = f"CMP{random.randint(1000,9999)}"

    try:

        with open("data/complaints.json","r") as file:
            complaints = json.load(file)

    except:
        complaints = []

    complaints.append({
        "ticket_id": ticket_id,
        "order_id": order_id,
        "issue": issue
    })

    with open("data/complaints.json","w") as file:

        json.dump(
            complaints,
            file,
            indent=4
        )

    return ticket_id
