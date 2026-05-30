from defs.base_table_def import BaseTableDef


class MonsterCommonDrop(BaseTableDef):
    def __init__(self):
        super().__init__('monster_common_drop')
        self.id = None
        self.name = None
        self.common_drop = None
        self.common_drop_adjustment = None
        self.common_drop_group_idx = None
