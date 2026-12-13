import copy
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('profiles', ROOT/'scripts/analyze_tv_profiles.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class TVProfiles(unittest.TestCase):
    def setUp(self):
        self.records = [r for part in ['core','stocks'] for r in mod.parse(mod.PROOF/('tv-profiles-'+part+'-2026-12-13.txt'))]

    def test_full_native_aggregate_coverage(self):
        self.assertEqual(len(self.records),51)
        self.assertEqual(len({(r['meta']['SRC'],r['meta']['TF']) for r in self.records}),51)
        self.assertTrue(all(len(r['metrics'])==27 for r in self.records))
        self.assertTrue(all(r['meta']['SRC'].startswith('BATS:') for r in self.records if r['liquidity']))

    def test_missing_or_duplicate_phase_model_is_rejected(self):
        raw=(mod.PROOF/'tv-profiles-core-2026-12-13.txt').read_text()
        row=next(l for l in raw.splitlines() if l.startswith('1;ST10/3;'))
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'bad.txt'
            path.write_text(raw.replace(row+'\n','',1))
            with self.assertRaisesRegex(ValueError,'27'):mod.parse(path)
            path.write_text(raw.replace(row,row+'\n'+row,1))
            with self.assertRaisesRegex(ValueError,'Duplicate'):mod.parse(path)

    def test_validation_selection_does_not_peek_at_later_phase(self):
        r=copy.deepcopy(self.records[0]);before=mod.select_validation(r)
        for model in mod.MODELS:r['metrics'][2,model]['sum_atr']=1e12 if model!=before else -1e12
        self.assertEqual(mod.select_validation(r),before)

    def test_provisional_selection_is_explicitly_viewed_data_and_withdraws_on_failure(self):
        r=next(copy.deepcopy(r) for r in self.records if r['meta']['SRC']=='OANDA:XAUUSD' and r['meta']['TF']=='45')
        self.assertTrue(mod.provisional_models(r))
        for model in mod.MODELS:r['metrics'][2,model]['avg_atr']=-1
        self.assertFalse(mod.provisional_models(r))
        reg=mod.registry(self.records)
        self.assertTrue(all(not p['untouched_oos_verified'] for p in reg['profiles']))
        self.assertEqual(reg,json.loads((ROOT/'cau-hinh/ho-so-tham-so-tv.json').read_text()))

    def test_no_loss_pf_is_missing_not_infinite_certainty(self):
        r=next(copy.deepcopy(r) for r in self.records if r['meta']['SRC']=='OANDA:XAUUSD' and r['meta']['TF']=='45')
        for model in mod.MODELS:r['metrics'][1,model]['pf']=float('nan')
        self.assertFalse(mod.provisional_models(r))


if __name__=='__main__':unittest.main()
