from defs.base_table_def import BaseTableDef


class CommonDrop(BaseTableDef):
    def __init__(self):
        super().__init__('common_drop')
        self.id = None
        self.name = None
