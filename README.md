
# Customer Support Ticket Management API

A REST API built using Python and Flask to manage customer support tickets.

## Project Overview

This project provides API functionality to create, retrieve, update, and delete customer support tickets.

## Technologies Used

- Python
- Flask
- SQLite
- REST API
- Swagger UI
- JSON

## Features

- Create support tickets
- Retrieve ticket details
- Update existing tickets
- Delete tickets
- Request validation
- JSON error handling
- HTTP status code handling
- SQLite database integration
- API documentation using Swagger UI

## API Documentation

Swagger UI is available at:

`/swagger`

## Database

SQLite is used to store customer support ticket information.

## Project Purpose

This project is developed to practise REST API development, API testing concepts, request validation, and SQL database integration.



## API Testing

API testing was performed using Postman.

### Testing Coverage

- Create Ticket (POST)
- Get All Tickets (GET)
- Get Ticket by ID (GET)
- Update Ticket (PUT)
- Delete Ticket (DELETE)
- API Key Authentication
- Invalid API Key Testing
- Missing Required Fields
- Invalid Data Type Validation
- Invalid JSON Testing

### Automated Testing

Postman JavaScript assertions were used to validate:
- HTTP status codes
- JSON responses
- Ticket creation responses
- Authentication and validation errors

### Postman Collection

The Postman collection is available in the project root:

`Customer Support Ticket Management API.postman_collection.json`