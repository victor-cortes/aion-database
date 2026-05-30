from defs.base_table_def import BaseTableDef

class ClientStringItem(BaseTableDef):
    def __init__(self):
        super().__init__('client_string_item')
        self.id = None
        self.name = None
        self.body = None


