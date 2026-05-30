class BaseTableDef:
    def __init__(self, table_name):
        self.table_name = table_name

    def from_el(self, el):
        for key in self.__dict__.keys():
            self.__dict__[key] = el.find(key).text if el.find(key) is not None else None

    def create_table_query(self):
        mapped = map(lambda k: f"\"{k}\" text", self.keys())
        return f"CREATE TABLE IF NOT EXISTS {self.table_name} ({','.join(mapped)});\n"

    def insert_header(self):
        columns = ','.join(map(lambda k: f"\"{k}\"", self.keys()))
        return f"INSERT INTO {self.table_name}({columns}) VALUES \n"

    def insert_item(self):
        item_dict = self.__dict__
        mapped_keys = map(lambda k: BaseTableDef.format_column_value(item_dict[k]) if item_dict[k] is not None else "null", self.keys())
        return f"({','.join(mapped_keys)})"

    def keys(self):
        return filter(lambda k: k != 'table_name', self.__dict__.keys())

    @staticmethod
    def format_column_value(value):
        replaced = str(value).replace('\'', '\'\'')
        return f"'{replaced}'"
