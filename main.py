import os
import xml.etree.ElementTree as ET

from defs.common_drop_item import CommonDropItem
from defs.item import Item
from defs.monster import Monster
from defs.monster_common_drop import MonsterCommonDrop

tags = {}

item_files = [
    "xml/Items.xml"
]

item_client_string_files = [
    "xml/client_strings_item.xml",
    "xml/client_strings_item2.xml",
]

monster_client_string_files = [
    "xml/client_strings_monster.xml",
    "xml/client_strings_npc.xml",
]

monster_files = [
    "xml/npcs.xml",
]

common_drop_files = [
    "xml/CommonDropItems.xml",
]


def load_name_i18n_lookup(files):
    lookup = {}
    for string_file in files:
        print(f"Reading {string_file} for i18n...")
        tree = ET.parse(string_file)
        root = tree.getroot()

        for string_el in root:
            name = _xml_text(string_el, 'name')
            body = _xml_text(string_el, 'body')
            if name:
                lookup[name] = body

    return lookup


def to_sql(items, definition, sql_name, name_i18n_lookup=None):
    os.makedirs(os.path.dirname(sql_name), exist_ok=True)

    with open(sql_name, "w", encoding='utf-8') as sql:
        it = definition()
        sql.write(it.create_table_query())
        sql.write(it.insert_header())

        for item_file in items:
            print(f"Reading {item_file}...")
            tree = ET.parse(item_file)
            root = tree.getroot()

            for item in root:
                new_item = definition()
                new_item.from_el(item)
                if name_i18n_lookup is not None and new_item.desc:
                    new_item.name_i18n = name_i18n_lookup.get(new_item.desc)
                sql.write(new_item.insert_item())

                if root[-1] == item and items[-1] == item_file:
                    sql.write('\n')
                else:
                    sql.write(',\n')


def items_to_sql(items, sql_name="sql/00-item.sql"):
    lookup = load_name_i18n_lookup(item_client_string_files)
    to_sql(items, Item, sql_name, name_i18n_lookup=lookup)


def monsters_to_sql(items, sql_name="sql/01-monster.sql"):
    lookup = load_name_i18n_lookup(monster_client_string_files)
    to_sql(items, Monster, sql_name, name_i18n_lookup=lookup)


def _xml_text(parent, tag):
    child = parent.find(tag)
    return child.text if child is not None else None


def monster_common_drops_to_sql(items, sql_name="sql/02-monster_common_drop.sql"):
    os.makedirs(os.path.dirname(sql_name), exist_ok=True)

    with open(sql_name, "w", encoding='utf-8') as sql:
        template = MonsterCommonDrop()
        sql.write(template.create_table_query())
        sql.write(template.insert_header())

        seq_id = 1
        first_row = True
        for item_file in items:
            print(f"Reading {item_file} for common drops...")
            tree = ET.parse(item_file)
            root = tree.getroot()

            for npc in root:
                monster_name = _xml_text(npc, 'name')
                items_info = npc.find('items_info')
                if items_info is None:
                    continue

                common_drops = items_info.find('common_drops')
                if common_drops is None:
                    continue

                for data in common_drops.findall('data'):
                    row = MonsterCommonDrop()
                    row.id = str(seq_id)
                    seq_id += 1
                    row.name = monster_name
                    row.common_drop = _xml_text(data, 'common_drop')
                    row.common_drop_adjustment = _xml_text(data, 'common_drop_adjustment')
                    row.common_drop_group_idx = _xml_text(data, 'common_drop_group_idx')

                    if not first_row:
                        sql.write(',\n')
                    sql.write(row.insert_item())
                    first_row = False

        sql.write('\n')


def common_drops_to_sql(items, sql_name="sql/03-common_drop_item.sql"):
    os.makedirs(os.path.dirname(sql_name), exist_ok=True)

    with open(sql_name, "w", encoding='utf-8') as sql:
        template = CommonDropItem()
        sql.write(template.create_table_query())
        sql.write(template.insert_header())

        seq_id = 1
        first_row = True

        for item_file in items:
            print(f"Reading {item_file} for common drop items...")
            tree = ET.parse(item_file)
            root = tree.getroot()

            for commondrop in root:
                common_drop_name = _xml_text(commondrop, 'name')
                items_el = commondrop.find('items')
                if items_el is None:
                    continue

                for data in items_el.findall('data'):
                    row = CommonDropItem()
                    row.id = str(seq_id)
                    seq_id += 1
                    row.common_drop = common_drop_name
                    row.item = _xml_text(data, 'item')
                    row.prob = _xml_text(data, 'prob')

                    if not first_row:
                        sql.write(',\n')
                    sql.write(row.insert_item())
                    first_row = False

        sql.write('\n')


items_to_sql(item_files)
monsters_to_sql(monster_files)
monster_common_drops_to_sql(monster_files)
common_drops_to_sql(common_drop_files)
