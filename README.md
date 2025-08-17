# Order Management System

This is a Django-based RESTful API for managing orders with role-based access control, developed by [fatysabzevari](https://github.com/fatysabzevari). The application supports two roles: **Manager** and **Customer**. Managers can view and manage all orders, while customers can only view and manage their own orders. The API is documented using Swagger (via `drf-spectacular`) and includes filtering capabilities for `order_date` and `total_price`.

The project is containerized using Docker and Docker Compose, with a PostgreSQL database for persistent storage.

## Table of Contents
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Setup Instructions](#setup-instructions)
- [Testing the API](#testing-the-api)
- [Running Automated Tests](#running-automated-tests)
- [Troubleshooting](#troubleshooting)
- [File Structure](#file-structure)
- [Technologies Used](#technologies-used)
- [Contributing](#contributing)
- [License](#license)

## Features
- **Role-Based Access Control**:
  - **Manager**: Can view, create, update, and delete all orders.
  - **Customer**: Can view, create, update, and delete only their own orders.
- **API Endpoints**:
  - `GET /api/orders/`: List orders (filtered by role).
  - `POST /api/orders/`: Create a new order.
  - `GET /api/orders/{id}/`: Retrieve a specific order.
  - `PUT /api/orders/{id}/`: Update an order.
  - `PATCH /api/orders/{id}/`: Partially update an order.
  - `DELETE /api/orders/{id}/`: Delete an order.
- **Filtering**: Supports filtering orders by `order_date` and `total_price`.
- **Swagger UI**: API documentation available at `http://127.0.0.1:8000/`.
- **Dockerized**: Uses Docker Compose for easy setup with Django and PostgreSQL.

## Prerequisites
- **Docker**: Version 20.10 or higher, with Docker Compose version 1.29 or higher.
- **Git**: For cloning the repository.
- **Python**: Version 3.10 or higher (optional, for local development without Docker).
- **PostgreSQL**: Managed via Docker (image: `postgres:14`).
- **Internet Connection**: To pull Docker images and install dependencies.

## Setup Instructions

### 1. Clone the Repository
Clone the project repository from GitHub and navigate to the project directory:
```bash
git clone https://github.com/fatysabzevari/order_management.git
cd order_management