"""Source contracts for independent panel visibility and compact trend rendering."""
import unittest
from pathlib import Path

PINE = (Path(__file__).resolve().parents[2] / 'tradingview/secPhan.pine').read_text()


class MobilePanel(unittest.TestCase):
    def test_independent_controls(self):
        self.assertIn('showInfo = input.bool(true, "Hiện bảng thông tin"', PINE)
        self.assertIn('showGuide = input.bool(false, "Hiện bảng hướng dẫn", group = grpGuide', PINE)
        self.assertIn('barstate.islast and showInfo and panelMode == "Đầy đủ"', PINE)
        self.assertIn('barstate.islast and showInfo and panelMode == "Chỉ xu hướng"', PINE)

    def test_compact_uses_existing_closed_bar_directions(self):
        block = PINE.split('// Bảng gọn chỉ có khung và hướng.')[1].split('// Bảng hướng dẫn độc lập')[0]
        self.assertIn('frameDirs.get(k)', block)
        self.assertIn('frameOn.get(k)', block)
        self.assertIn('f_tf(frameNames.get(k))', block)
        self.assertIn('"↑"', block)
        self.assertIn('"↓"', block)
        self.assertNotIn('request.security', block)
        self.assertNotIn('BUY', block)


if __name__ == '__main__':
    unittest.main()
