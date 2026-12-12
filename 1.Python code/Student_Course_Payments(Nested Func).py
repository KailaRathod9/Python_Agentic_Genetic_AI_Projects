
def process_payment(student_name, course_fee,paid_amount):

    def validate_payment():
        if paid_amount<=0:
            return False
        if paid_amount > course_fee:
            return False
        return True

    def calculate_balance():
        return course_fee - paid_amount

    def generate_receipt(balance):
        print("payment Reciept")
        print("===============")
        print("Student Name:",student_name)
        print("Course Fee:",course_fee)
        print("Paid Amount:",paid_amount)
        print("Balance:",balance)

    if validate_payment():
        balance = calculate_balance()
        generate_receipt(balance)
    else:
        print("Invalid Payment")

process_payment(student_name="Ashok",course_fee=10000,paid_amount=12000)

#=====================================#
def process_payment(student_name, course_fee, paid_amount):

    def validate_payment():
        if paid_amount <= 0:
            return False
        return True

    def calculate_balance():
        return course_fee - paid_amount

    def generate_receipt(balance):
        print("\nPayment Receipt")
        print("================")
        print("Student Name :", student_name)
        print("Course Fee   :", course_fee)
        print("Paid Amount  :", paid_amount)

        if balance > 0:
            print("Balance Due  :", balance)
        elif balance < 0:
            print("Refund       :", abs(balance))
        else:
            print("Status       : Paid in Full")

    if validate_payment():
        balance = calculate_balance()
        generate_receipt(balance)
    else:
        print("Invalid Payment")


process_payment(
    student_name="Ashok",
    course_fee=10000,
    paid_amount=12000
)


