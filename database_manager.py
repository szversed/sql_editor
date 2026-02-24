# Database Manager

class DatabaseManager:
    def __init__(self, database_name):
        self.database_name = database_name

    def connect(self):
        """Connect to the database."""
        print(f'Connected to {self.database_name}')

    def create_table(self, table_name, columns):
        """Create a table in the database."""
        print(f'Table {table_name} created with columns: {columns}')

    def insert_data(self, table_name, data):
        """Insert data into the table."""
        print(f'Data {data} inserted into table {table_name}')

    def fetch_data(self, table_name):
        """Fetch data from the table."""
        print(f'Fetched data from table {table_name}')

    def delete_table(self, table_name):
        """Delete a table from the database."""
        print(f'Table {table_name} deleted.')
