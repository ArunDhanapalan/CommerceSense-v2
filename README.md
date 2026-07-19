# CommerceSense v2

A simple OOP-based supermarket storefront and inventory management application. This project provides both a command-line interface (CLI) and a web-based UI built using Streamlit.

## Features

- **Inventory Management**: Add products, update quantities, edit prices, search the stock list, and delete items. Protected by a login gate.
- **Storefront**: View available stock in an aligned tabular format, search for items, add products to a shopping cart, and calculate totals with 18% GST.
- **Input Validation**: Prevents negative stock levels, duplicate records, and invalid inputs (strings in numeric fields) without crashing.

## Project Structure

- `main.py`: Contains the core OOP models (Item, Inventory, Cart), custom exceptions, and the CLI execution flow.
- `app.py`: Streamlit-based web storefront importing the backend classes.

## Running the Application

### CLI Interface
To run the terminal application directly:
```bash
python main.py
```

### Web Interface
To install Streamlit and run the browser storefront:
```bash
pip install streamlit
streamlit run app.py
```

## Default Credentials

The Manager Dashboard login details are:
- **Username**: admin
- **Password**: admin
