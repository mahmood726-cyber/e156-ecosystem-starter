from decimal import Decimal as D
alpha=D('.05')
# Table A.9 p43: FDR-adjusted video vs text, conversational items only.
p=[D(x) for x in '0.120 .000693 .110 .321 .120 .914 .128 .128 .128 .128 .038 .110 .380 .872 .712 .299 .179 .860 .872 .713 .828 .153 .482 .482 .128 .828'.split()]
assert len(p)==26
assert [i for i,v in enumerate(p) if v<alpha]==[1,10]
assert D('.0385')<alpha
assert D('.0006935')<alpha
assert D('.91')-D('.74')==D('.17')
print('26 agent-rating items; 2 below .05:',p[1],p[10])
print('Happy to see again: 17 percentage points; both significance classifications robust to displayed rounding.')
# Positive control: Figure 6C six selected criteria
assert all(p[i]>alpha for i in [3,4,11,15,22,24])
print('All six Figure 6C selected items have p > .05.')