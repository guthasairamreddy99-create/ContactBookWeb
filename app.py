import streamlit as st
import os

FILE_NAME = "contacts.txt"

# Create file if it doesn't exist
if not os.path.exists(FILE_NAME):
    open(FILE_NAME, "w").close()

st.title("📒 Contact Book Application")

menu = st.sidebar.selectbox(
    "Choose an Option",
    ["Add Contact", "View Contacts", "Search Contact"]
)

# Add Contact
if menu == "Add Contact":
    st.header("➕ Add Contact")

    name = st.text_input("Name")
    phone = st.text_input("Phone Number")
    email = st.text_input("Email")

    if st.button("Save Contact"):
        with open(FILE_NAME, "a") as file:
            file.write(f"{name},{phone},{email}\n")

        st.success("Contact Saved Successfully!")

# View Contacts
elif menu == "View Contacts":
    st.header("📋 View Contacts")

    with open(FILE_NAME, "r") as file:
        contacts = file.readlines()

    if contacts:
        for contact in contacts:
            data = contact.strip().split(",")

            st.write(f"👤 Name : {data[0]}")
            st.write(f"📞 Phone : {data[1]}")
            st.write(f"📧 Email : {data[2]}")
            st.write("----------------------")
    else:
        st.warning("No Contacts Found")

# Search Contact
elif menu == "Search Contact":
    st.header("🔍 Search Contact")

    search = st.text_input("Enter Name")

    if st.button("Search"):
        found = False

        with open(FILE_NAME, "r") as file:
            for contact in file:
                if search.lower() in contact.lower():
                    data = contact.strip().split(",")

                    st.success("Contact Found!")
                    st.write(f"👤 Name : {data[0]}")