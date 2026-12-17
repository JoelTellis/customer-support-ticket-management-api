
# =================================
#     CUSTOMER SUPPORT SYSTEM
# =================================

# Import JSON to save ticket data permanently
import json

# Import datetime to get current date and time
from datetime import datetime

# Function to save all tickets into JSON file
def save_tickets():

    with open("tickets.json", "w") as file:
        json.dump(tickets, file, indent=4)


# Function to load previously saved tickets
def load_tickets():

    try:
        with open("tickets.json", "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []


# # Load previously saved tickets
# tickets = load_tickets()

# # Set ticket counter based on existing tickets
# ticket_counter = len(tickets) + 1


# Load previously saved tickets
tickets = load_tickets()

# Find the highest existing ticket number
if tickets:
    ticket_numbers = [
        int(ticket["ticket_id"].replace("TKT", ""))
        for ticket in tickets
    ]

    # Generate the next ticket number
    ticket_counter = max(ticket_numbers) + 1

else:
    # Start from 1 if no tickets exist
    ticket_counter = 1


# Main program starts here
while True:

    # Display the main menu
    print("\n================================")
    print("     CUSTOMER SUPPORT SYSTEM")
    print("================================")
    print("1. Create New Ticket")
    print("2. View All Tickets")
    print("3. Search Ticket by ID")
    print("4. Search Ticket by Customer Name")
    print("5. Update Ticket Status")
    print("6. Delete Ticket")
    print("7. View Dashboard")
    print("8. View Tickets by Priority")
    print("9. Exit")

    # choice = input("Enter your choice (1-7): ")


    # Get a valid menu choice
    while True:

      choice = input("Enter your choice (1-9): ").strip()

    # Check whether the choice is valid
      if choice in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 9.")


    # Option 1: Create a new ticket
    if choice == "1":

        # Get a valid customer name
        while True:

            # Ask the user to enter customer name
            customer_name = input("Enter customer name: ").strip()

            # Check whether the name is empty
            if customer_name == "":
                print("Customer name cannot be empty. Please try again.")
            else:
                break

        # Get a valid issue description
        while True:

            # Ask the user to enter the issue description
            issue = input("Enter issue description: ").strip()

            # Check whether the issue description is empty
            if issue == "":
                print("Issue description cannot be empty. Please try again.")
            else:
                break

        # Get a valid ticket priority
        while True:

            # Ask the user to enter ticket priority
            priority = input("Enter ticket priority (Low/Medium/High): ").strip()

            # Check whether the entered priority is valid
            if priority.lower() in ["low", "medium", "high"]:

                # Convert the priority into title case
                priority = priority.capitalize()

                # Stop the loop if a valid priority is entered
                break

            else:
                print("Invalid priority. Please enter Low, Medium or High.")

        # Get the current date and time
        ticket_date = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        # Generate a unique ticket ID
        ticket_id = "TKT" + str(ticket_counter).zfill(3)

        # Store ticket details in a dictionary
        ticket = {
            "ticket_id": ticket_id,
            "customer_name": customer_name,
            "issue": issue,
            "priority": priority,
            "status": "Open",
            "Date": ticket_date
        }

        # Add the ticket to the tickets list
        tickets.append(ticket)

        # Save tickets after creating a new ticket
        save_tickets()

        # Increase ticket counter
        ticket_counter += 1

        print("\nTicket saved successfully!")

        # Display the created ticket
        print("\nTicket Details")
        print("-------------------------")
        print("Ticket ID:", ticket_id)
        print("Customer Name:", customer_name)
        print("Issue:", issue)
        print("Priority:", priority)
        print("Date:", ticket_date)
        print("Status:", ticket["status"])

    # Option 2: View all tickets
    elif choice == "2":

        # Check whether the tickets list is empty
        if not tickets:
            print("No tickets found.")

        else:
            # Loop through each ticket
            for ticket in tickets:

                print("\n-------------------------")
                print("Ticket ID:", ticket["ticket_id"])
                print("Customer Name:", ticket["customer_name"])
                print("Issue:", ticket["issue"])
                print("Priority:", ticket["priority"])
                print("Date:", ticket["Date"])
                print("Status:", ticket["status"])

    # Option 3: Search ticket by ID
    elif choice == "3":

        search_id = input("Enter Ticket ID: ").strip().upper()

        # Track whether the ticket is found
        found = False

        # Search through all tickets
        for ticket in tickets:

            if ticket["ticket_id"] == search_id:

                print("\nTicket Found!")
                print("-------------------------")
                print("Ticket ID:", ticket["ticket_id"])
                print("Customer Name:", ticket["customer_name"])
                print("Issue:", ticket["issue"])
                print("Priority:", ticket["priority"])
                print("Date:", ticket["Date"])
                print("Status:", ticket["status"])

                found = True
                break

        # Display message if ticket is not found
        if not found:
            print("Ticket not found.")

        # Option 4: Search ticket by customer name
    elif choice == "4":

        # Ask the user to enter customer name
        search_name = input("Enter customer name: ").strip().lower()

        # Track whether any ticket is found
        found = False

        # Search through all tickets
        for ticket in tickets:

            # Compare customer names without case sensitivity
            if search_name in ticket["customer_name"].lower():

                # Display matching ticket details
                print("\nTicket Found!")
                print("-------------------------")
                print("Ticket ID:", ticket["ticket_id"])
                print("Customer Name:", ticket["customer_name"])
                print("Issue:", ticket["issue"])
                print("Priority:", ticket["priority"])
                print("Date:", ticket["Date"])
                print("Status:", ticket["status"])

                found = True

        # Display message if no ticket is found
        if not found:
            print("No tickets found for this customer.")

    # Option 5: Update ticket status
    elif choice == "5":

        update_id = input("Enter Ticket ID to update: ").strip().upper()

        # Track whether the ticket is found
        found = False

        # Search for the ticket
        for ticket in tickets:

            if ticket["ticket_id"] == update_id:

                print("\nCurrent Status:", ticket["status"])

                # Get a valid ticket status
                while True:

                    # Ask for the new status
                    new_status = input(
                        "Enter new status (Open/In Progress/Closed): "
                    )

                    # Remove extra spaces from the input
                    new_status = new_status.strip()

                    # Check whether the entered status is valid
                    if new_status.lower() in ["open", "in progress", "closed"]:

                        # Convert the status into title case
                        new_status = new_status.title()

                        # Update the ticket status
                        ticket["status"] = new_status

                        # Save the updated ticket details into JSON file
                        save_tickets()

                        print("\nTicket status updated successfully!")
                        print("New Status:", ticket["status"])

                        # Stop the loop
                        break

                    else:
                        print("Invalid status. Please enter Open, In Progress or Closed.")

                found = True
                break

        # Display message if ticket is not found
        if not found:
            print("Ticket not found.")

        # Option 6: Delete a ticket
    elif choice == "6":

        # Ask the user for the Ticket ID
        delete_id = input("Enter Ticket ID to delete: ").strip().upper()

        # Track whether the ticket is found
        found = False

        # Search through all tickets
        for ticket in tickets:

            if ticket["ticket_id"] == delete_id:

                # Display ticket details before deletion
                print("\nTicket Found!")
                print("Customer Name:", ticket["customer_name"])
                print("Issue:", ticket["issue"])

                # Confirm before deleting
                confirm = input("Are you sure you want to delete this ticket? (Yes/No): ")

                if confirm.strip().lower() == "yes":

                    # Remove the ticket from the list
                    tickets.remove(ticket)

                    # Save updated ticket list into JSON
                    save_tickets()

                    print("Ticket deleted successfully!")

                else:
                    print("Ticket deletion cancelled.")

                found = True
                break

        # Display message if ticket is not found
        if not found:
            print("Ticket not found.")


    # Option 7: View Ticket Dashboard
    elif choice == "7":

        # Calculate total number of tickets
        total_tickets = len(tickets)

        # Count tickets based on their status
        open_tickets = sum(1 for ticket in tickets if ticket["status"] == "Open")
        in_progress_tickets = sum(1 for ticket in tickets if ticket["status"] == "In Progress")
        closed_tickets = sum(1 for ticket in tickets if ticket["status"] == "Closed")

        # Count tickets based on their priority
        high_priority = sum(1 for ticket in tickets if ticket["priority"] == "High")
        medium_priority = sum(1 for ticket in tickets if ticket["priority"] == "Medium")
        low_priority = sum(1 for ticket in tickets if ticket["priority"] == "Low")

        # Display dashboard
        print("\n================================")
        print("       TICKET DASHBOARD")
        print("================================")

        print("Total Tickets:", total_tickets)

        print("\nTicket Status Summary")
        print("-------------------------")
        print("Open Tickets:", open_tickets)
        print("In Progress Tickets:", in_progress_tickets)
        print("Closed Tickets:", closed_tickets)

        print("\nTicket Priority Summary")
        print("-------------------------")
        print("High Priority:", high_priority)
        print("Medium Priority:", medium_priority)
        print("Low Priority:", low_priority)



    # Option 9: Exit the program
    elif choice == "9":

        print("Exiting Customer Support System. Goodbye!")
        break

    # Handle invalid menu selections
    else:
        print("Invalid choice. Please select between 1 and 8.")
