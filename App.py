
# Import Flask and request
from flask import Flask, jsonify, request

from database import get_db_connection

from flask_swagger_ui import get_swaggerui_blueprint

# Create Flask application
app = Flask(__name__)

# Swagger configuration
SWAGGER_URL = '/swagger'
API_URL = '/static/swagger.json'

# Create Swagger UI blueprint
swaggerui_blueprint = get_swaggerui_blueprint(
    SWAGGER_URL,
    API_URL,
    config={
        'app_name': "Customer Support System API"
    }
)

# Register Swagger blueprint
app.register_blueprint(swaggerui_blueprint, url_prefix=SWAGGER_URL)

# What does this do?
# - /swagger creates the Swagger documentation page.
# - /static/swagger.json specifies where API documentation will be stored.
# - register_blueprint() connects Swagger UI to your Flask application.

# API Authentication Key
API_KEY = "mysecret123"




# Function to check API authentication
def check_api_key():

    # Read API key from request headers
    api_key = request.headers.get("x-api-key")

    # Compare provided key with our API key
    if api_key == API_KEY:
        return True

    # Reject unauthorized requests
    return False


# What does this function do?
# - Reads the API key from request headers.
# - Compares it with mysecret123.
# - Returns True if the key matches.
# - Returns False if the key is missing or incorrect.


from functools import wraps

# Authentication decorator
def require_api_key(func):

    @wraps(func)
    def decorated_function(*args, **kwargs):

        # Check API key
        if not check_api_key():

            # Reject unauthorized request
            return jsonify({
                "message": "Unauthorized access. Invalid API key."
            }), 401

        # Allow request if API key is valid
        return func(*args, **kwargs)

    return decorated_function






# Temporary ticket data
tickets = [
    {
        "ticket_id": "TKT001",
        "customer_name": "Rahul",
        "issue": "Login problem",
        "status": "Open"
    },
    {
        "ticket_id": "TKT002",
        "customer_name": "Priya",
        "issue": "Payment issue",
        "status": "Closed"
    }
]


# Home API
@app.route('/')
def home():
    return {"message": "Customer Support API is running"}


# # GET API
# @app.route('/tickets', methods=['GET'])
# def get_tickets():
#     return {
#         "tickets": tickets,
#         "total_tickets": len(tickets)
#     }


@app.route('/tickets', methods=['GET'])
@require_api_key
def get_tickets():

    # Connect to database
    conn = get_db_connection()
    cursor = conn.cursor()

    # Retrieve all tickets
    cursor.execute("SELECT * FROM tickets")

    # Fetch all records
    tickets = cursor.fetchall()

    # Close database connection
    conn.close()

    # Convert database records into JSON format
    ticket_list = []

    for ticket in tickets:
        ticket_list.append({
            "id": ticket[0],
            "ticket_id": ticket[1],
            "customer_name": ticket[2],
            "issue": ticket[3],
            "status": ticket[4]
        })

    # Return tickets as JSON
    return jsonify(ticket_list), 200



# POST API


# POST API - Create a new ticket with validation
# @app.route('/tickets', methods=['POST'])


# def create_ticket():

#     # Read JSON data from Postman
#     data = request.get_json(silent=True)

#     # Check whether JSON data is provided
#     if data is None:
#         return {
#             "error": "Invalid or missing JSON data"
#         }, 400

#     # Check whether the request contains a JSON object
#     if not isinstance(data, dict):
#         return {
#             "error": "Request body must be a JSON object"
#         }, 400

#     # Check mandatory fields
#     if "customer_name" not in data or "issue" not in data:
#         return {
#             "error": "Customer name and issue are required"
#         }, 400
    
#     # Step 14: Check for unexpected fields
#     allowed_fields = ["customer_name", "issue"]

#     extra_fields = set(data.keys()) - set(allowed_fields)

#     if extra_fields:
#         return {
#             "error": "Unexpected fields are not allowed",
#             "extra_fields": list(extra_fields)
#         }, 400


#     # Step 13: Check data types
#     if not isinstance(data["customer_name"], str):
#         return {
#             "error": "Customer name must be text"
#         }, 400

#     if not isinstance(data["issue"], str):
#         return {
#             "error": "Issue must be text"
#         }, 400

#     # Check whether fields contain empty values
#     if not data["customer_name"].strip():
#         return {
#             "error": "Customer name cannot be empty"
#         }, 400

#     if not data["issue"].strip():
#         return {
#             "error": "Issue description cannot be empty"
#         }, 400

#     # Create a new ticket
#     new_ticket = {
#         "ticket_id": f"TKT{len(tickets) + 1:03d}",
#         "customer_name": data["customer_name"].strip(),
#         "issue": data["issue"].strip(),
#         "status": "Open"
#     }

#     # Add ticket to the list
#     tickets.append(new_ticket)

#     # Return successful response
#     return {
#         "message": "Ticket created successfully",
#         "ticket": new_ticket
#     }, 201

@app.route('/tickets', methods=['POST'])
@require_api_key
def create_ticket():

    # Get JSON data from the request
    data = request.get_json()

    # Check whether JSON data is provided
    if not data:
        return jsonify({"error": "Invalid JSON"}), 400

    # Get customer details
    customer_name = data.get('customer_name')
    issue = data.get('issue')

    # # Validate required fields
    # if not customer_name or not issue:
    #     return jsonify({"error": "Customer name and issue are required"}), 400

    # Validate required fields
    if not customer_name or not issue:
        return jsonify({"error": "Customer name and issue are required"}), 400

    # Validate data types
    if not isinstance(customer_name, str) or not isinstance(issue, str):
       return jsonify({"error": "Customer name and issue must be text"}), 400

  # Validate empty spaces
    if not customer_name.strip() or not issue.strip():
       return jsonify({"error": "Fields cannot contain only spaces"}), 400

    # Generate ticket ID
    import uuid
    ticket_id = "TKT" + str(uuid.uuid4())[:6].upper()

    # Connect to database
    conn = get_db_connection()
    cursor = conn.cursor()

    # Insert ticket into database
    cursor.execute("""
        INSERT INTO tickets (ticket_id, customer_name, issue, status)
        VALUES (?, ?, ?, ?)
    """, (ticket_id, customer_name, issue, "Open"))

    # Save changes and close connection
    conn.commit()
    conn.close()

    # Return success response
    return jsonify({
        "message": "Ticket created successfully",
        "ticket_id": ticket_id
    }), 201



# # GET API - Search ticket by ID
# @app.route('/tickets/<ticket_id>', methods=['GET'])
# def get_ticket_by_id(ticket_id):

#     # Search for the ticket in the ticket list
#     for ticket in tickets:

#         # Check whether the ticket ID matches
#         if ticket["ticket_id"] == ticket_id:

#             # Return the matching ticket
#             return {
#                 "ticket": ticket
#             }, 200

#     # Return error if ticket is not found
#     return {
#         "message": "Ticket not found"
#     }, 404


# GET API - Search ticket by ID
@app.route('/tickets/<ticket_id>', methods=['GET'])
@require_api_key
def get_ticket_by_id(ticket_id):

    # Connect to database
    conn = get_db_connection()
    cursor = conn.cursor()

    # Search for ticket using Ticket ID
    cursor.execute(
        "SELECT * FROM tickets WHERE ticket_id = ?",
        (ticket_id,)
    )

    # Fetch matching ticket
    ticket = cursor.fetchone()

    # Close database connection
    conn.close()

    # Check whether ticket exists
    if ticket is None:
        return jsonify({
            "message": "Ticket not found"
        }), 404

    # Return matching ticket
    return jsonify({
        "ticket": {
            "id": ticket[0],
            "ticket_id": ticket[1],
            "customer_name": ticket[2],
            "issue": ticket[3],
            "status": ticket[4]
        }
    }), 200






# # PUT API - Update ticket details to the list
# @app.route('/tickets/<ticket_id>', methods=['PUT'])
# def update_ticket(ticket_id):

#     # Read updated data from Postman
#     data = request.get_json()

#     # Search for the ticket
#     for ticket in tickets:

#         if ticket["ticket_id"] == ticket_id:

#             # Update ticket status if provided
#             if "status" in data:
#                 ticket["status"] = data["status"]

#             # Update issue if provided
#             if "issue" in data:
#                 ticket["issue"] = data["issue"]

#             # Return updated ticket
#             return {
#                 "message": "Ticket updated successfully",
#                 "ticket": ticket
#             }, 200

#     # Ticket not found
#     return {
#         "message": "Ticket not found"
#     }, 404


# PUT API - Update ticket details to the database 
@app.route('/tickets/<ticket_id>', methods=['PUT'])
@require_api_key
def update_ticket(ticket_id):

    # Read updated data from Postman
    data = request.get_json()

    # Check whether JSON data is provided
    if not data:
        return jsonify({"message": "Invalid JSON"}), 400

    # Connect to database
    conn = get_db_connection()
    cursor = conn.cursor()

    # Check whether ticket exists
    cursor.execute(
        "SELECT * FROM tickets WHERE ticket_id = ?",
        (ticket_id,)
    )

    ticket = cursor.fetchone()

    # Ticket not found
    if ticket is None:
        conn.close()
        return jsonify({"message": "Ticket not found"}), 404

    # Get existing values
    new_status = data.get("status", ticket[4])
    new_issue = data.get("issue", ticket[3])

    # Update ticket details in database
    cursor.execute("""
        UPDATE tickets
        SET status = ?, issue = ?
        WHERE ticket_id = ?
    """, (new_status, new_issue, ticket_id))

    # Save changes
    conn.commit()

    # Retrieve updated ticket
    cursor.execute(
        "SELECT * FROM tickets WHERE ticket_id = ?",
        (ticket_id,)
    )

    updated_ticket = cursor.fetchone()

    # Close database connection
    conn.close()

    # Return updated ticket
    return jsonify({
        "message": "Ticket updated successfully",
        "ticket": {
            "id": updated_ticket[0],
            "ticket_id": updated_ticket[1],
            "customer_name": updated_ticket[2],
            "issue": updated_ticket[3],
            "status": updated_ticket[4]
        }
    }), 200



# # DELETE API - Delete a ticket
# @app.route('/tickets/<ticket_id>', methods=['DELETE'])
# def delete_ticket(ticket_id):

#     # Search for the ticket
#     for ticket in tickets:

#         if ticket["ticket_id"] == ticket_id:

#             # Remove the ticket from the list
#             tickets.remove(ticket)

#             # Return success response
#             return {
#                 "message": "Ticket deleted successfully",
#                 "deleted_ticket": ticket
#             }, 200

#     # Ticket not found
#     return {
#         "message": "Ticket not found"
#     }, 404


# DELETE API - Delete a ticket
@app.route('/tickets/<ticket_id>', methods=['DELETE'])
@require_api_key
def delete_ticket(ticket_id):

    # Connect to database
    conn = get_db_connection()
    cursor = conn.cursor()

    # Check whether ticket exists
    cursor.execute(
        "SELECT * FROM tickets WHERE ticket_id = ?",
        (ticket_id,)
    )

    ticket = cursor.fetchone()

    # Ticket not found
    if ticket is None:
        conn.close()
        return jsonify({"message": "Ticket not found"}), 404

    # Delete ticket from database
    cursor.execute(
        "DELETE FROM tickets WHERE ticket_id = ?",
        (ticket_id,)
    )

    # Save database changes
    conn.commit()

    # Close database connection
    conn.close()

    # Return success response
    return jsonify({
        "message": "Ticket deleted successfully",
        "deleted_ticket": {
            "id": ticket[0],
            "ticket_id": ticket[1],
            "customer_name": ticket[2],
            "issue": ticket[3],
            "status": ticket[4]
        }
    }), 200




# Start Flask server
if __name__ == '__main__':
    app.run(debug=True)
