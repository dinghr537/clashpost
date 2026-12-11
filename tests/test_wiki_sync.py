"""Cases that previously mixed villages, lost currencies or changed source meaning."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from sync_wiki_data import VillageFilter, SourceTables, headers_and_rows, source_cell, extra_info, duration_value, is_unit_image, REVIEWED_IMAGES, page_content, history_rows, preserve_balance_update, preserve_pending_verification


class WikiSyncTests(unittest.TestCase):
    def test_undertaker_spawn_count_and_range_are_not_transposed(self):
        headers = ['Preferred Target', 'Damage Multiplier', 'Attack Type', 'Housing Space',
                   'Movement Speed', 'Attack Speed', 'Range', 'Spawned Units', 'Special Abilities']
        row = ['Defenses', 'Wall (Damage x5)', 'Single Target', '80', '24', '1s',
               '4', '0.8 tiles', 'Tombstone Terror']
        corrected = headers_and_rows([headers, row])[1][0]
        self.assertEqual(corrected[6:8], ['0.8 tiles', '4'])
        self.assertEqual(headers_and_rows([headers, corrected])[1][0], corrected)

    def test_parent_refresh_keeps_separately_pinned_summon_tables(self):
        parent = {'sourceTableIndex': 2}
        child_url = 'https://clashofclans.fandom.com/wiki/Frost_Yeti/Frostmite?oldid=626990'
        summon = [{'sourceTableIndex': i, 'sourceRevisionUrl': child_url} for i in (-1, -2)]
        incoming = [parent]
        preserve_balance_update({'tables': [parent, *summon]}, incoming, '2026-12-05')
        self.assertEqual(incoming, [parent, *summon])

    def test_pending_value_cannot_be_silently_reintroduced(self):
        from copy import deepcopy
        table = {'sourceTableIndex': 3, 'headers': ['Level', 'Cost'],
                 'rows': [[source_cell('1'), {'status': 'unknown', 'value': None, 'raw': '?',
                                               'verification': 'pending'}]]}
        reviewed = {'tables': [table]}
        incoming = deepcopy(table)
        incoming['rows'][0][1] = source_cell('100')
        with self.assertRaisesRegex(ValueError, '待核实数值发生变化'):
            preserve_pending_verification(reviewed, [incoming])
        incoming['rows'][0][1] = source_cell('?')
        preserve_pending_verification(reviewed, [incoming])
        self.assertEqual(incoming['rows'][0][1]['verification'], 'pending')

    def test_old_snapshot_cannot_undo_reviewed_balance_update(self):
        from copy import deepcopy
        child = {'sourceTableIndex': -1, 'headers': ['Level', 'Hitpoints'],
                 'rows': [[source_cell('1'), source_cell('7650')]]}
        current = {'sourceTableIndex': 3, 'headers': ['Level', 'Hitpoints'],
                   'rows': [[source_cell('1'), source_cell('15300')]]}
        record = {'sync': {'balanceUpdate': {'appliedOn': '2026-10-20',
                  'fields': [{'table': 3, 'header': 'Hitpoints', 'levels': '1–1'},
                             {'table': -1, 'header': 'Hitpoints', 'levels': '1–1'}]}},
                  'tables': [current, child]}
        with self.assertRaisesRegex(ValueError, '来源日期早于'):
            preserve_balance_update(record, [deepcopy(current)], '2026-10-13')
        stale = deepcopy(current)
        stale['rows'][0][1] = source_cell('14500')
        with self.assertRaisesRegex(ValueError, '不一致'):
            preserve_balance_update(record, [stale], '2026-10-21')
        incomplete = deepcopy(current)
        incomplete['headers'][1] = 'Damage'
        with self.assertRaisesRegex(ValueError, '字段缺失'):
            preserve_balance_update(record, [incomplete], '2026-10-21')
        fresh = [deepcopy(current)]
        preserve_balance_update(record, fresh, '2026-10-21')
        self.assertEqual(fresh, [current, child])

    def test_history_accepts_date_and_patch_with_optional_type_column(self):
        for first in ('Date', 'Patch'):
            for middle in ([], ['Type'], ['Update']):
                table = [[first, *middle, 'Description'],
                         ['May 26, 2026', *(['Balance'] if middle else []), 'Reduced HP from 6200 to 6000.'],
                         ['July 14th 2026', *(['Balance'] if middle else []), 'Reduced HP from 6000 to 5900.']]
                events = history_rows(table, '2026-10-13')
                self.assertEqual([e['date'] for e in events], ['2026-05-26', '2026-07-14'])
                self.assertIn('5900', events[1]['description'])

    def test_history_keeps_date_uncertainty_and_does_not_silently_drop_new_formats(self):
        table = [['Patch', 'Description'], ['February 23?, 2026', 'Change'], ['July 13-14, 2026', 'Event']]
        events = history_rows(table, '2026-10-13')
        self.assertTrue(events[0]['dateUncertain'])
        self.assertEqual(events[1]['dateEnd'], '2026-07-14')
        self.assertEqual(events[1]['dateRaw'], 'July 13-14, 2026')
        self.assertEqual(history_rows(table, '2026-01-31'), [])
        self.assertIsNone(history_rows([['Sound Effect', 'Description'], ['2026', 'Sound']], '2026-10-13'))
        with self.assertRaisesRegex(ValueError, 'Unrecognised history date'):
            history_rows([['Date', 'Description'], ['Summer 2026', 'Change']], '2026-10-13')

    def test_new_pages_require_an_authored_chinese_layout(self):
        with self.assertRaisesRegex(ValueError, '先按同类原页面'):
            page_content({'unitId': 'test-uncreated-unit'}, {})

    def test_sync_preserves_authored_page_body_and_description(self):
        original = ('---\ntitle: 战宠小屋\nmodule: upgrade-home\n'
                    'description: 英雄配战宠\ndataSyncedOn: 2026-02-23\ndataReviewedOn: 2026-03-01\n---\n\n'
                    '<script setup>\nconst columns = ["等级", "生命值", "解锁的战宠"];\n</script>\n'
                    '<SmallTitle>重要说明</SmallTitle>\n\n战宠升级不占用实验室时间。\n'
                    '<a href="/upgrade/0280-L.A.S.S.I">莱希</a>\n'
                    '<template #history>原来的更新历史</template>\n')
        record = {'module': 'upgrade-home', 'sync': {'syncedOn': '2026-10-14'}}
        result = page_content({'unitId': '0487-Pet-House'}, record, existing_text=original)
        self.assertEqual(result.split('\n---', 1)[1], original.split('\n---', 1)[1])
        self.assertIn('description: 英雄配战宠', result)
        self.assertIn('dataSyncedOn: 2026-10-14', result)
        self.assertNotIn('dataReviewedOn:', result)
        self.assertEqual(result.count('dataSyncedOn:'), 1)
        self.assertEqual(page_content({'unitId': '0487-Pet-House'}, record, existing_text=result), result)

    def test_only_reviewed_exact_unit_images_enter_gallery(self):
        unit = '0013-Ruin-Witch'
        image = {'name': 'Ruin_Witch1.png', 'url': REVIEWED_IMAGES[unit + '/Ruin_Witch1.png']['sourceUrl']}
        self.assertTrue(is_unit_image(image, unit))
        self.assertFalse(is_unit_image(image, '0014-Ruin-Knight'))
        self.assertFalse(is_unit_image({**image, 'url': image['url'] + '&changed=1'}, unit))
        for unit, filename in [('07e3-Rocket-Backpack', 'Rocket_Backpack_Range1.jpg'),
                               ('0287-Phoenix', 'Phoenix1.webp'),
                               ('0200-Barbarian-King', 'Barbarian_King_3D_preview.png'),
                               ('20c1-Skeleton', 'Barbarian1.png')]:
            self.assertFalse(is_unit_image({'name': filename, 'url': 'https://example.com/' + filename}, unit))

    def test_transcluded_villages_are_not_mixed(self):
        source = ('<div class="wds-tabber"><ul>'
                  '<li data-hash="Home_Village">Home</li><li data-hash="Builder_Base">Builder</li>'
                  '<li data-hash="Clan_Capital">Capital</li></ul>'
                  '<div class="wds-tab__content"><div>home</div></div>'
                  '<div class="wds-tab__content"><div>builder</div></div>'
                  '<div class="wds-tab__content"><div>capital</div></div></div>')
        for village, wanted, excluded in [('Home_Village', 'home', 'builder'), ('Builder_Base', 'builder', 'capital'), ('Clan_Capital', 'capital', 'home')]:
            parser = VillageFilter(village); parser.feed(source)
            result = ''.join(parser.output)
            self.assertIn('>' + wanted + '<', result)
            self.assertNotIn('>' + excluded + '<', result)

    def test_builder_resource_alt_survives_nonsemantic_filename(self):
        parser = SourceTables()
        parser.feed('<table><tr><th>Level</th><th>Research Cost<img data-image-key="ElixirB.png" alt="Builder Elixir"></th><th>Research Time</th></tr><tr><td>1</td><td>10,000</td><td>30m</td></tr></table>')
        headers, rows, _ = headers_and_rows(parser.tables[0])
        info = extra_info(headers, rows, parser.image_rows[0][0], 'upgrade-bh', 'research')
        self.assertEqual(info[0]['icon'], 'Elixir2')
        self.assertFalse(info[0]['noGoldPass'])
        self.assertEqual(info[1]['type'], 'time')

    def test_grouped_equipment_keeps_all_three_ore_costs(self):
        parser = SourceTables()
        parser.feed('<table><tr><th rowspan="2">Level</th><th colspan="3">Upgrade Cost</th></tr>'
                    '<tr><th>Shiny Ore</th><th>Glowy Ore</th><th>Starry Ore</th></tr>'
                    '<tr><td>3</td><td>240</td><td>20</td><td>0</td></tr></table>')
        headers, rows, _ = headers_and_rows(parser.tables[0])
        info = extra_info(headers, rows, [], 'upgrade-home', 'research')
        self.assertEqual([item['icon'] for item in info], ['Shiny_Ore', 'Glowy_Ore', 'Starry_Ore'])
        self.assertTrue(all(item['noGoldPass'] for item in info))
        self.assertEqual(rows, [['3', '240', '20', '0']])

    def test_zero_unknown_and_inapplicable_are_different(self):
        self.assertEqual(source_cell('Free')['value'], 0)
        self.assertEqual(source_cell('0')['status'], 'known')
        self.assertEqual(source_cell('Varies')['status'], 'unknown')
        self.assertEqual(source_cell('N/A')['status'], 'not_applicable')
        self.assertEqual(source_cell('None', 'Build Time')['status'], 'not_applicable')
        self.assertEqual(source_cell('None', 'Preferred Target')['status'], 'known')

    def test_same_level_condition_variants_are_not_deduplicated(self):
        headers, rows, _ = headers_and_rows([['Level', 'Hitpoints', 'Town Hall Level'], ['1', '600', '4'], ['1', '1000', '5'], ['1', '1400', '6']])
        self.assertEqual(len(rows), 3)
        self.assertEqual([row[-1] for row in rows], ['4', '5', '6'])

    def test_multiple_cost_columns_keep_their_own_resources(self):
        info = extra_info(['Level', 'Cost', 'Cumulative Cost', 'Cost'], [['5', '20000', '36000', '20000']], [None, 'Gold', 'Gold', 'Elixir'], 'upgrade-home', 'building')
        self.assertEqual([item['icon'] for item in info], ['Gold', 'Gold', 'Elixir'])
        self.assertEqual([item['noGoldPass'] for item in info], [False, True, False])

    def test_ore_capacity_is_not_an_upgrade_cost(self):
        info = extra_info(['Level', 'Ore Capacity / Shiny Ore', 'Build Cost'], [['1', '10000', '600000']], [None, 'Shiny_Ore', 'Elixir'], 'upgrade-home', 'building')
        self.assertEqual([item['column'] for item in info], [2])

    def test_boost_prices_do_not_get_upgrade_discounts(self):
        info = extra_info(['Level', 'Boost Cost'], [['1', '25000']], [None, 'Dark_Elixir'], 'upgrade-home', 'research')
        self.assertTrue(info[0]['noGoldPass'])

    def test_duration_is_days_hours_minutes_seconds(self):
        self.assertEqual(duration_value('5d 12h'), '5,12,0,0')
        self.assertEqual(duration_value('30s'), '0,0,0,30')
        self.assertEqual(duration_value('Instant'), '0')


if __name__ == '__main__':
    unittest.main()
