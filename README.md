# Bottle CRUD CLI

A simple Command Line Interface (CLI) application built with Python to manage a collection of bottles. This application performs full CRUD (Create, Read, Update, Delete) operations and persists data in a PostgreSQL database.

## Features

- **Add Bottle**: Store bottle details including name, brand, and capacity (ml).
- **List All Bottles**: View all registered bottles in a formatted table.
- **Update Bottle**: Modify existing bottle records by ID.
- **Delete Bottle**: Remove bottle records from the database.
- **Database Persistence**: Uses PostgreSQL for reliable data storage.

## Prerequisites

Before running this application, ensure you have the following installed:

- **Python 3.x**: [Download Python](https://www.python.org/downloads/)
- **PostgreSQL**: [Download PostgreSQL](https://www.postgresql.org/download/)
- **pip**: Python package installer (usually comes with Python).

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd simple-crud-app
   ```

2. **Set up a Virtual Environment** (Recommended):
   ```bash
   # Create virtual environment
   python -m venv venv

   # Activate virtual environment
   # On Windows:
   .\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

The application uses environment variables for database connectivity.

1. Create a `.env` file in the root directory by copying the example:
   ```bash
   cp .env.example .env
   ```
2. Open the `.env` file and update it with your PostgreSQL credentials:
   ```env
   DB_NAME=your_db_name
   DB_USER=your_username
   DB_PASSWORD=your_password
   DB_HOST=localhost
   DB_PORT=5432
   ```

## Usage

To start the application, run:

```bash
python main.py
```

Follow the on-screen menu to interact with the system:
1. **Add Bottle**: Follow prompts to enter name, brand, and capacity.
2. **List All Bottles**: Displays a table of all records.
3. **Update Bottle**: Enter the ID and provide new values (or skip to keep current).
4. **Delete Bottle**: Enter the ID of the bottle to remove.
5. **Exit**: Closes the application.

## Project Structure

- `main.py`: The entry point containing the CLI menu logic.
- `database.py`: Handles PostgreSQL connection and SQL execution.
- `.env`: (Local only) Stores sensitive database credentials.
- `requirements.txt`: List of Python library dependencies.
- `.gitignore`: Specifies files to be ignored by Git (like `venv` and `.env`).

## License

This project is open-source and available under the [MIT License](LICENSE).
