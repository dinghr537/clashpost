"""Catch source-key mistakes before they hide levels or merge separate entities."""
from copy import deepcopy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from sync_wiki_data import DraftTablePending, check_draft_replacement, source_cell, validate_table_levels, preserve_table_corrections


def table(index, headers, rows):
    return {'sourceTableIndex': index, 'headers': headers,
            'rows': [[source_cell(str(cell)) for cell in row] for row in rows]}


class TableVisibilityTests(unittest.TestCase):
    def test_partial_public_table_does_not_replace_equipment_draft(self):
        draft = table(-1, ['Level', 'Damage'], [[1, 35], [2, 42]])
        record = {'sync': {'status': 'draft'}, 'tables': [draft]}
        for incomplete in ([], [table(2, ['Level', 'Cost'], [[1, 0], [2, 120]])],
                           [table(2, ['Level', 'Damage'], [[1, 38]])]):
            with self.subTest(tables=incomplete), self.assertRaises(DraftTablePending):
                check_draft_replacement(record, incomplete)
        # Published values may change and columns may move.
        check_draft_replacement(record, [table(2, ['Damage', 'Level'], [[38, 1], [46, 2]])])

    def test_duplicate_levels_require_distinct_prerequisites(self):
        ambiguous = table(3, ['Level', 'Hitpoints'], [[11, 2500], [11, 2700]])
        with self.assertRaisesRegex(ValueError, '重复等级'):
            validate_table_levels([ambiguous])
        variants = table(3, ['Level', 'Hitpoints', 'Town Hall Level Required'],
                         [[1, 700, 4], [1, 1000, 5]])
        validate_table_levels([variants])
        variants['rows'].append(deepcopy(variants['rows'][0]))
        with self.assertRaisesRegex(ValueError, '重复等级'):
            validate_table_levels([variants])

    def test_referenced_child_level_must_be_available(self):
        parent = table(2, ['Level', 'Child Level'], [[17, 4], [18, 4]])
        child = table(4, ['Level', 'Hitpoints'], [[1, 100], [2, 200], [3, 300]])
        references = [{'table': 2, 'column': 'Child Level', 'targetTable': 4}]
        with self.assertRaisesRegex(ValueError, '关联单位缺少等级'):
            validate_table_levels([parent, child], references)
        child['rows'].append([source_cell('4'), source_cell('400')])
        validate_table_levels([parent, child], references)

    def test_sync_cannot_merge_reviewed_entities_again(self):
        current = table(2, ['Helper', 'Town Hall Level Required'], [['A', 10], ['B', 10]])
        reviewed = {'tables': [current], 'sync': {'reviewedTableCorrections': [{'table': 2}]}}
        merged = table(2, current['headers'], [['A B', 10]])
        with self.assertRaisesRegex(ValueError, '条目缺失'):
            preserve_table_corrections(reviewed, [merged])
        expanded = deepcopy(current)
        expanded['rows'].append([source_cell('C'), source_cell('11')])
        preserve_table_corrections(reviewed, [expanded])

    def test_sync_cannot_restore_a_reviewed_source_typo(self):
        current = table(4, ['Level', 'Hitpoints'], [[2, 3500], [3, 3700], [4, 3900]])
        reviewed = {'tables': [current], 'sync': {'reviewedTableCorrections': [
            {'table': 4, 'cells': [{'level': 3, 'header': 'Hitpoints', 'originalRaw': '3.700'}]}
        ]}}
        source_typo = deepcopy(current)
        source_typo['rows'][1][1] = source_cell('3.700')
        with self.assertRaisesRegex(ValueError, '数值发生变化'):
            preserve_table_corrections(reviewed, [source_typo])
        preserve_table_corrections(reviewed, [deepcopy(current)])

    def test_sync_cannot_restore_reviewed_fixed_attributes(self):
        current = table(2, ['Preferred Target', 'Movement Speed'], [['Heroes', 24]])
        reviewed = {'tables': [current], 'sync': {'reviewedTableCorrections': [
            {'table': 2, 'cells': [{'rowKey': 'Heroes', 'header': 'Movement Speed'}]}
        ]}}
        previous_source = table(2, current['headers'], [['Heroes', 32]])
        with self.assertRaisesRegex(ValueError, '数值发生变化'):
            preserve_table_corrections(reviewed, [previous_source])
        preserve_table_corrections(reviewed, [deepcopy(current)])


if __name__ == '__main__':
    unittest.main()
