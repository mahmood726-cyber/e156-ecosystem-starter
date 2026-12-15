# Independent single-row diagnostics; not a corrected meta-analysis.
import math
def odds(a,n,b,m):
    v=a*(m-b)/(b*(n-a))
    s=math.sqrt(1/a+1/(n-a)+1/b+1/(m-b))
    return v,math.exp(math.log(v)-1.95996398454*s),math.exp(math.log(v)+1.95996398454*s)
for name, row in [('published_severe_malaria_row',(9,51,31,88)),('primary_text_8_control_children',(1,447,8,447)),('primary_caption_9_control_children',(1,447,9,447))]:
    print(name, *(f'{v:.4f}' for v in odds(*row)),sep=',')
