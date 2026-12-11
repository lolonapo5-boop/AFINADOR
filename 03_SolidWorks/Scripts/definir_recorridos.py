from cad import *
import json
out=ROOT/'03_SolidWorks/Mazos';out.mkdir(exist_ok=True)
r={}
def add(n,pts,rad=.45):r[n]={'radio':rad,'puntos':pts}
for i,(x,endx) in enumerate([(109.4,19),(110.65,122)]):
 add(['BAT_NEG','BAT_POS'][i],[[x,62,21.4],[x,68,22],[endx,68,22],[endx,72,24],[endx,77,24],[endx,77,23.25]])
add('BAT_SERIE',[[68.2,77,23.25],[68.7,77,24],[72,77,24],[72,77,23.25]])
add('ENTRADA',[[36,30,21.4],[36,37,22.1],[25,37,22.1],[25,20,22.1]],1.0)
add('SPK',[[117.05,38.7,18.7],[117.05,31,18.7],[130.5,31,18.7],[130.5,32,18.7],[130.5,32,5.5],[130.5,26,5.5],[128.84,26,5.5]],1.1)
for i in range(7):
 y=21+1.25*i
 add('OLED_'+str(i+1),[[76+2.54*i,47,16.3],[76+2.54*i,47+.9*i,23.8],[128.9+.9*i,47+.9*i,23.8],[128.9+.9*i,34.5+.7*i,23.8],[128.9+.9*i,34.5+.7*i,12.4],[33.8+.7*i,34.5+.7*i,12.4],[33.8+.7*i,34.5+.7*i,11.2],[33.8+.7*i,y,11.2],[39,y,11.2],[40,y,8.4],[42.25,y,8.4]],.3)
(out/'Recorridos.json').write_text(json.dumps({'unidades':'mm globales','tipo':'corredores nominales; sin curvatura de fabricacion','recorridos':r},indent=2),encoding='utf8')
