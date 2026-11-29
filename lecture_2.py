# User se information receive kar rahe hain.

name = input("Enter your name: ")

email = input("Enter your email: ")

city = input("Enter your city: ")


# strip() extra spaces remove karega.
# title() name aur city ko proper format karega.
clean_name = name.strip().title()

clean_email = email.strip().lower()

clean_city = city.strip().title()


# Email ki basic validation.
# startswith() aur endswith() string methods hain.
if clean_email.endswith(".com") and "@" in clean_email:

    # f-string ki madad se dynamic message bana rahe hain.
    print(f"Welcome {clean_name}!")

    print(f"Your email is: {clean_email}")

    print(f"Your city is: {clean_city}")

else:

    # Agar email basic format check pass nahi karta.
    print("Invalid email format!")