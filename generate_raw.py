"""Creates data_raw.csv: a SIMULATED aircraft-day log calibrated to public Air Astana disclosures.
It is not company data. Random seed: 42. Data entry errors are injected on purpose."""
import numpy as np, pandas as pd
rng = np.random.default_rng(42)
days = pd.date_range('2025-01-01', '2026-09-30')

# Fleet: A320 family, per ch-aviation snapshot (Aug 2026), IDs are invented
fleet = []
for brand, typ, eng, n in [('Air Astana','A320neo','PW1100G',11), ('Air Astana','A321neo','PW1100G',4),
                           ('Air Astana','A321neoLR','PW1100G',14), ('Air Astana','A321ceo','V2500',3),
                           ('FlyArystan','A320neo','PW1100G',13), ('FlyArystan','A320ceo','V2500',15)]:
    for _ in range(n):
        fleet.append((f"AC{len(fleet)+1:02d}", brand, typ, eng))
pw = [f[0] for f in fleet if f[3] == 'PW1100G']

# Engine-grounded aircraft per month. Anchored: peak 13 (summer 2025); H1-2026 about 60% below H1-2025;
# Q3-2026 about 5 fewer than Q3-2025. Other months are assumptions.
target = [6,6,7,8,9,12, 13,13,11,9,8,7,  4,3,3,3,3,3,  8,8,6]
# Spare engines: 13 (2025) -> 15 (end 2025) -> 21 (end Q1 2026) -> 26 (mid 2026)
def spares(d):
    for start, v in [('2026-07-01',26), ('2026-04-01',21), ('2026-01-01',15), ('2025-01-01',13)]:
        if d >= pd.Timestamp(start): return v
block = {'A320neo':10.5, 'A321neo':10.5, 'A321neoLR':12.5, 'A321ceo':10, 'A320ceo':10}
sector = {'A320neo':2.3, 'A321neo':2.6, 'A321neoLR':4.2, 'A321ceo':2.6, 'A320ceo':2.3}

engine_down, streak, maint, rows = [], {f[0]:0 for f in fleet}, {f[0]:0 for f in fleet}, []
for d in days:
    m = (d.year-2025)*12 + d.month - 1
    engine_down = [a for a in engine_down if rng.random() > 1/45]        # engine arrives, aircraft returns
    while len(engine_down) > target[m]: engine_down.pop(0)
    while len(engine_down) < target[m]: engine_down.append(rng.choice([a for a in pw if a not in engine_down]))
    ind = 11*min(d.dayofyear,365)/365 if d.year == 2025 else 27*d.dayofyear/365  # 11 in 2025, ~2.5x in 2026
    for a, brand, typ, eng in fleet:
        if maint[a] == 0 and rng.random() < 0.006: maint[a] = int(rng.integers(1,6))
        engine = a in engine_down
        other = (not engine) and maint[a] > 0
        maint[a] = max(0, maint[a]-1)
        g = int(engine or other)
        streak[a] = streak[a]+1 if g else 0
        season = 'peak' if d.month in (6,7,8) else 'off-peak'
        h = 0.0 if g else round(float(np.clip(rng.normal(block[typ] + (1 if season=='peak' else 0), 1.8), 2, 18)), 1)
        fl = 0 if g else max(1, int(round(h/sector[typ] + rng.normal(0,.4))))
        rows.append([d.strftime('%Y-%m-%d'), a, brand, typ, eng, season,
                     'engine_unavailable' if engine else 'other_maintenance' if other else 'none',
                     spares(d), int(ind), streak[a], h, fl, g])
cols = 'date aircraft_id brand aircraft_type engine_family season ground_reason spare_engines shop_inductions_ytd days_grounded_streak block_hours flights grounded'.split()
df = pd.DataFrame(rows, columns=cols).astype(object)

# ---- inject typical export errors
n = len(df); pick = lambda share: rng.choice(n, int(n*share), replace=False)
for i in pick(.10): df.iat[i,0] = pd.Timestamp(df.iat[i,0]).strftime('%d.%m.%Y')
for i in pick(.05): df.iat[i,0] = pd.Timestamp(df.at[i,'date'] if '-' in df.at[i,'date'] else pd.to_datetime(df.at[i,'date'], dayfirst=True)).strftime('%d/%m/%Y')
for i in pick(.06): df.at[i,'brand'] = 'KC' if df.at[i,'brand']=='Air Astana' else 'Fly Arystan'
for i in pick(.05): df.at[i,'engine_family'] = {'PW1100G':'PW-1100G','V2500':'v2500'}[df.at[i,'engine_family']]
for i in pick(.04): df.at[i,'grounded'] = 'yes' if df.at[i,'grounded']==1 else 'no'
for i in pick(.03): df.at[i,'block_hours'] = str(df.at[i,'block_hours']).replace('.',',')
for i in pick(.008): df.at[i,'block_hours'] = ''
for i in pick(.003): df.at[i,'block_hours'] = rng.choice([-1, 99])
df = pd.concat([df, df.iloc[pick(.012)]]).sample(frac=1, random_state=42)
df.to_csv('data_raw.csv', index=False)
print(len(df))
