request = input("Enter your request: ").lower().split()

problems_section = ["problems", "problem", "bug", "error"]
sales_section = ["buy", "price", "order"]
complaint_section = ["refund", "complaint"]

for word in request:
    if word in problems_section:
        print("Technical Support")
        break

    elif word in sales_section:
        print("Sales")
        break

    elif word in complaint_section:
        print("Complaint")
        break

else:
    print("Unknown")
