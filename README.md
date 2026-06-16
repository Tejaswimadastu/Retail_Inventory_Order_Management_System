# 🛒 Retail Inventory & Order Management System

## Overview

Retail Inventory & Order Management System is a Command-Line Interface (CLI) application built with Python and Supabase/PostgREST to streamline retail operations. The system enables businesses to manage products, customers, orders, payments, and sales reports efficiently from a centralized platform.

The application automates inventory tracking, order processing, payment management, and business reporting, helping retailers improve operational efficiency and decision-making.

---

## Features

### Product Management

* Add new products
* View product catalog
* Filter products by category
* Manage stock quantities
* Track product information

### Customer Management

* Add customers
* Update customer details
* Delete customer records
* Search customers
* View customer database

### Order Management

* Create customer orders
* View order details
* Cancel orders
* Automatic stock deduction
* Order status tracking

### Payment Processing

* Process customer payments
* Track payment status
* Refund payments
* Automatic order status updates

### Business Reports

* Top-selling products
* Revenue analytics
* Orders per customer
* Frequent customer analysis
* Sales performance insights

---

## Technology Stack

### Backend

* Python 3

### Database

* Supabase
* PostgreSQL
* PostgREST API

### CLI Framework

* Python Command-Line Interface

### Data Processing

* Pandas (Optional Analytics)

### Development Tools

* Git & GitHub

---

## Project Structure

```text
Retail_Inventory_Order_Management_System/
│
├── requirements.txt
├── README.md
│
└── src/
    ├── cli/
    │   └── main.py
    │
    ├── config/
    │   └── config.py
    │
    ├── services/
    │   ├── product_service.py
    │   ├── customer_service.py
    │   ├── order_service.py
    │   ├── payment_service.py
    │   └── report_service.py
    │
    └── database/
        └── supabase_connection.py
```

---

## System Workflow

```text
Customer Places Order
          │
          ▼
Check Product Inventory
          │
          ▼
Create Order
          │
          ▼
Update Stock
          │
          ▼
Generate Payment
          │
          ▼
Process Payment
          │
          ▼
Generate Reports
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/Tejaswimadastu/Retail_Inventory_Order_Management_System.git
cd Retail_Inventory_Order_Management_System
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Database Configuration

Configure your Supabase credentials inside:

```text
src/config.py
```

Example:

```python
SUPABASE_URL = "your_supabase_url"
SUPABASE_API_KEY = "your_api_key"
```

> Never commit API keys or sensitive credentials to GitHub.

---

## Database Tables

The system uses the following tables:

### Products

* product_id
* name
* sku
* price
* stock
* category

### Customers

* customer_id
* name
* email
* phone
* city

### Orders

* order_id
* customer_id
* order_date
* status
* total_amount

### Order Items

* order_item_id
* order_id
* product_id
* quantity
* price

### Payments

* payment_id
* order_id
* payment_method
* payment_status
* payment_date

---

## Running the Application

Run the CLI application:

```bash
python src/cli/main.py
```

---

## Product Commands

### Add Product

```bash
python src/cli/main.py product add \
--name "Laptop" \
--sku "LP123" \
--price 50000 \
--stock 10 \
--category "Electronics"
```

### List Products

```bash
python src/cli/main.py product list \
--limit 10 \
--category "Electronics"
```

---

## Customer Commands

### Add Customer

```bash
python src/cli/main.py customer add \
--name "John Doe" \
--email "john@example.com" \
--phone "9876543210" \
--city "Mumbai"
```

### Update Customer

```bash
python src/cli/main.py customer update \
--id 1 \
--phone "9123456780" \
--city "Pune"
```

### Delete Customer

```bash
python src/cli/main.py customer delete --id 1
```

### Search Customer

```bash
python src/cli/main.py customer search \
--email "john@example.com"
```

---

## Order Commands

### Create Order

```bash
python src/cli/main.py order create \
--customer 1 \
--item 1:2 2:1
```

### View Order

```bash
python src/cli/main.py order show --order 1
```

### Cancel Order

```bash
python src/cli/main.py order cancel --order 1
```

---

## Payment Commands

### Process Payment

```bash
python src/cli/main.py payment process \
--order 1 \
--method Cash
```

### Refund Payment

```bash
python src/cli/main.py payment refund --order 1
```

---

## Reporting Commands

### Top Selling Products

```bash
python src/cli/main.py report top-products --limit 5
```

### Revenue Report

```bash
python src/cli/main.py report revenue
```

### Orders Per Customer

```bash
python src/cli/main.py report orders-per-customer
```

### Frequent Customers

```bash
python src/cli/main.py report frequent-customers --min-orders 2
```

---

## Business Rules

* Payments are automatically created as **PENDING** when an order is placed.
* Only customers without existing orders can be deleted.
* Cancelling an order automatically restores product stock.
* Payment refunds are generated when eligible orders are cancelled.
* Reports are generated using live inventory, order, and payment data.

---

## Applications

* Retail Store Management
* Inventory Tracking
* Customer Relationship Management
* Sales Monitoring
* Revenue Analytics
* Order Processing Systems

---

## Future Enhancements

* Web Dashboard
* Barcode Scanner Integration
* Supplier Management
* Multi-Store Support
* Real-Time Inventory Tracking
* Automated Purchase Orders
* Email Invoice Generation
* Business Intelligence Dashboard

---

## Author

**Tejaswi Madastu**

GitHub: https://github.com/Tejaswimadastu

---

## License

This project is licensed under the MIT License.
