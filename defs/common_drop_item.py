from defs.base_table_def import BaseTableDef


class CommonDropItem(BaseTableDef):
    def __init__(self):
        super().__init__('common_drop_item')
        self.id = None
        self.common_drop = None
        self.item = None
        self.prob = None
