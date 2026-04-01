def create_invoice(customer,amount):
    return f"Invoice created for {customer} for amount ${amount:.2f}"

def send_email(customer, invoice):
    return f"Email sent to {customer} with invoice: {invoice}"

invoice = create_invoice("John Doe", 150.00)
email_status = send_email("John Doe", invoice)

print(email_status)