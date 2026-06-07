from apollo_service import search_people
from email_template import generate_email
from resend_service import send_email

domain = input("Enter company domain: ")

results = search_people(domain)

people = results.get("people", [])

if not people:
    print("No contacts found.")
    exit()

print("\nCONTACTS FOUND\n")

valid_people = []

for index, person in enumerate(people):

    name = person.get("name")
    title = person.get("title")
    email = person.get("email")

    print(f"{index + 1}. {name}")
    print(f"Title: {title}")
    print(f"Email: {email}")
    print()

    if email:
        valid_people.append(person)

confirm = input("Send emails to valid contacts? (y/n): ")

if confirm.lower() == "y":

    for person in valid_people:

        name = person.get("name")
        email = person.get("email")

        email_content = generate_email(
            name,
            domain
        )

        response = send_email(
            email,
            "Quick Introduction",
            email_content
        )

        print(response)

else:
    print("Email sending cancelled.")