contact = {
    "name": "Ana Silva",
    "email": "ana@example.com",
    "city": "Lisbon",
}

# Print:
#   Name: Ana Silva
#   Email: ana@example.com
#   City: Lisbon
#
# Then add a "phone" of 555-0182 and print:
#   Fields: 4
#   Phone: 555-0182
#   Has fax: False


contact = {
    "name": "Ana Silva",
    "email": "ana@example.com",
    "city": "Lisbon",
}

print("Name:", contact["name"])
print("Email:", contact["email"])
print("City:", contact["city"])

contact["phone"] = "555-0182"

print("Fields:", len(contact))
print("Phone:", contact["phone"])
print("Has fax:", "fax" in contact)

