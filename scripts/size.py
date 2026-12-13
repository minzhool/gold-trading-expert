"""Linear position-size estimate; all money inputs in account currency."""
import argparse
from decimal import Decimal as D, ROUND_FLOOR
p=argparse.ArgumentParser(description=__doc__)
for name in ['equity','risk_pct','remaining','distance','tick_size','tick_value','cost_per_lot','min_lot','step','max_lot']:
    p.add_argument('--'+name.replace('_','-'),type=D,required=True)
a=p.parse_args()
if any(not v.is_finite() for v in vars(a).values()) or any(getattr(a,k)<=0 for k in ['equity','distance','tick_size','tick_value','min_lot','step','max_lot']) or not D(0)<a.risk_pct<=D(3) or min(a.remaining,a.cost_per_lot)<0 or a.max_lot<a.min_lot:
    p.error('Invalid inputs')
budget=min(a.equity*a.risk_pct/100,a.remaining)
loss=a.distance/a.tick_size*a.tick_value+a.cost_per_lot
lots=(min(budget/loss,a.max_lot)/a.step).to_integral_value(rounding=ROUND_FLOOR)*a.step
if lots<a.min_lot:
    print('NO TRADE: minimum volume exceeds risk budget or available cap')
else:
    print(f'Estimated lots: {lots}; estimated loss: {lots*loss}; budget: {budget}. Check margin and broker constraints separately.')
