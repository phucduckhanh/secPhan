"""Prevent reference data from becoming an unsupported broker/profit assertion."""
import copy
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('stock_catalog', ROOT / 'scripts/stock_catalog.py')
catalog_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(catalog_module)


class StockCatalogTests(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads(catalog_module.CATALOG.read_text())
        self.snapshot = json.loads(catalog_module.SNAPSHOT.read_text())

    def test_actual_sources_do_not_become_execution_or_profit_proof(self):
        rows = catalog_module.load_rows(self.catalog, self.snapshot)
        self.assertEqual(len(rows), 31)
        self.assertTrue(all('Cboe One' in r['actual_feed_label'] for r in rows))
        self.assertTrue(all(r['profit_rank'] is None and r['selected_parameters'] is None for r in rows))
        self.assertTrue(all(r['stability_status'] == 'pending' for r in rows))
        self.assertEqual(self.catalog['primary_source'], 'TradingView')

    def test_missing_or_mismatched_observations_fail_closed(self):
        missing = copy.deepcopy(self.snapshot)
        missing['observations'].pop()
        with self.assertRaisesRegex(ValueError, 'coverage'):
            catalog_module.load_rows(self.catalog, missing)
        wrong = copy.deepcopy(self.snapshot)
        wrong['observations'][0]['reference_symbol'] = 'EXNESS:MSFT'
        with self.assertRaisesRegex(ValueError, 'mismatch'):
            catalog_module.load_rows(self.catalog, wrong)

    def test_duplicate_and_nonfinite_liquidity_are_rejected(self):
        duplicate = copy.deepcopy(self.catalog)
        duplicate['stocks'].append(copy.deepcopy(duplicate['stocks'][0]))
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            catalog_module.load_rows(duplicate, self.snapshot)
        self.snapshot['observations'][0]['avg_volume_30d_display'] = float('nan')
        with self.assertRaisesRegex(ValueError, 'Invalid'):
            catalog_module.load_rows(self.catalog, self.snapshot)

    def test_research_source_is_tradingview_only(self):
        self.catalog['primary_source'] = 'Other'
        with self.assertRaisesRegex(ValueError, 'TradingView'):
            catalog_module.load_rows(self.catalog, self.snapshot)

    def test_generated_artifacts_are_current(self):
        for path, expected in catalog_module.artifacts(self.catalog, self.snapshot).items():
            self.assertEqual(path.read_text(), expected, str(path))


if __name__ == '__main__':
    unittest.main()
