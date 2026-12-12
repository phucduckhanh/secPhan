import importlib.util
import unittest
from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[2]
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
cb=load('chi_bao',ROOT/'nghien-cuu/chi_bao.py')
ngay=load('ngay_vn',ROOT/'du-lieu-vn/scripts/ngay_vn.py')
class Research(unittest.TestCase):
    def test_rma_sma_seed(self):
        np.testing.assert_allclose(cb.rma(pd.Series([1.,2.,3.,7.,4.]),3),[np.nan,np.nan,2,11/3,34/9],equal_nan=True)
    def test_rma_missing_values(self):
        np.testing.assert_allclose(cb.rma(pd.Series([np.nan,1.,np.nan,3.,np.nan,8.]),2),[np.nan,np.nan,np.nan,2,2,5],equal_nan=True)
    def test_supertrend_known_bands(self):
        d=pd.DataFrame(dict(high=[101,103,105,99,96],low=[99,101,103,95,92],close=[100,103,104,96,93]))
        dr,line=cb.supertrend(d,1,1)
        self.assertEqual(dr.tolist(),[-1,1,1,-1,-1])
        np.testing.assert_allclose(line,[102,99,102,106,98])
    def test_warmup_not_a_signal(self):
        d=pd.DataFrame(dict(high=[101]*8,low=[99]*8,close=[100]*8))
        dr,line=cb.supertrend(d,3,3)
        self.assertEqual(dr.tolist(),[0,0,-1,-1,-1,-1,-1,-1])
        self.assertEqual(cb.lat(dr).sum(),0)
        self.assertTrue(line.iloc[:2].isna().all())
    def test_prefix_causality(self):
        rng=np.random.default_rng(13); c=100+np.cumsum(rng.normal(0,2,200)); d=pd.DataFrame(dict(close=c,high=c+rng.uniform(0,4,200),low=c-rng.uniform(0,4,200)))
        direction,line=cb.supertrend(d)
        for end in [20,57,108,199]:
            a,b=cb.supertrend(d.iloc[:end]); np.testing.assert_array_equal(a,direction.iloc[:end]); np.testing.assert_allclose(b,line.iloc[:end],equal_nan=True)
    def test_vn_midnight_filter(self):
        for stamp,want in [('2026-12-11T17:00:00Z',True),('2026-12-12T16:59:59Z',True),('2026-12-12T17:00:00Z',False),('2026-12-11T16:59:59Z',False),('2026-12-12T09:00:00+07:00',True),('2026-12-12T09:00:00',False),(None,False),('invalid',False)]:
            with self.subTest(stamp=stamp): self.assertEqual(ngay.thuoc_ngay_vn(stamp,'2026-12-12'),want)
if __name__=='__main__': unittest.main()
