"""Stock exit-only survey rules adapted from secPhan. No ST parameters are inferred.

Source: secPhan 2.1.2 symRules (research rounds 6–7); COST D uses its
existing chart-exit profile. These are exploratory, not untouched OOS.
"""

# provider, ticker, exact chart timeframe, lower-timeframe exit, source note
STOCK_EXIT_PROFILES = (
    ('BATS', 'AAPL', 'D', 0, '+76.8 +203.4'),
    ('BATS', 'AMZN', '15', 1, '+10.8 +0.8'),
    ('BATS', 'AMZN', '240', 1, '+11.7 -6.3'),
    ('BATS', 'COST', 'D', 0, 'hồ sơ riêng ST14/2'),
    ('BATS', 'META', '45', 0, '-9.7 +18.4'),
    ('BATS', 'NVDA', '240', 0, '+10.7 +164.6'),
    ('BATS', 'NVDA', 'D', 0, '+282.7 +408.9'),
    ('BATS', 'QQQ', '240', 0, '+23.9 +44.3'),
    ('BATS', 'QQQ', 'D', 0, '+58.9 +113.0'),
    ('BATS', 'SPY', '15', 1, '-1.9 -4.4'),
    ('BATS', 'SPY', 'D', 0, '+10.5 +48.6'),
    ('BATS', 'TSLA', '15', 0, '-2.2 +9.2'),
    ('HOSE', 'FPT', 'D', 0, '+59.1 +110.2'),
    ('HOSE', 'MWG', 'D', 0, '+33.6 +99.1'),
    ('HOSE', 'TCB', 'D', 0, '+23.8 +94.7'),
)

def find_stock_exit(provider, ticker, timeframe):
    tf = "D" if timeframe.upper() == "1D" else timeframe.upper()
    key = (provider.upper(), ticker.upper(), tf)
    return next((r for r in STOCK_EXIT_PROFILES if r[:3] == key), None)


def pine_rules():
    return "|" + "|".join(f"{p}:{s}@{tf}={rule}" for p, s, tf, rule, _ in STOCK_EXIT_PROFILES) + "|"
