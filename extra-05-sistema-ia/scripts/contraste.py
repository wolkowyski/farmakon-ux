import json,sys
def lin(c):
    c=c/255; return c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
def L(h):
    h=h.lstrip('#'); r,g,b=(int(h[i:i+2],16) for i in (0,2,4)); return 0.2126*lin(r)+0.7152*lin(g)+0.0722*lin(b)
def cr(a,b):
    la,lb=sorted([L(a),L(b)],reverse=True); return (la+0.05)/(lb+0.05)
claro=dict(fondo='#f7f5f0',superficie='#ffffff',sutil='#eeeae2',principal='#1a1a1a',secundario='#57534c',sobre_accion='#ffffff',deshab='#5f5a53',sobre_acento_suave='#1a1a1a',accion='#1a1a1a',presionada='#3a3630',accion_deshab='#e2ddd3',borde_suave='#d9d4ca',borde_fuerte='#807a70',acento='#f2b33d',acento_suave='#fbe9c2',foco='#1a1a1a',error='#b3261e',error_suave='#fbe4e1',exito='#1e7a46',exito_suave='#e3f1e6',sobre_acento='#1a1a1a')
oscuro=dict(fondo='#141311',superficie='#1e1c19',sutil='#29261f',principal='#f2efe8',secundario='#b9b2a6',sobre_accion='#1a1a1a',deshab='#a19a8e',sobre_acento_suave='#f7e3b5',accion='#f2b33d',presionada='#f6c565',accion_deshab='#33302a',borde_suave='#3a3631',borde_fuerte='#8a8378',acento='#f2b33d',acento_suave='#3b3117',foco='#f2b33d',error='#ff8a80',error_suave='#3a1b18',exito='#7fd3a1',exito_suave='#173226',sobre_acento='#141311')
# (texto, fondo, minimo, uso)
pares=[('principal','fondo',4.5,'Texto principal sobre fondo'),('principal','superficie',4.5,'Texto principal sobre superficie'),('secundario','fondo',4.5,'Texto secundario sobre fondo'),('secundario','superficie',4.5,'Texto secundario sobre superficie'),('secundario','sutil',4.5,'Texto secundario sobre superficie sutil'),('deshab','accion_deshab',4.5,'Texto deshabilitado sobre botón deshabilitado'),('deshab','fondo',4.5,'Texto deshabilitado sobre fondo'),('sobre_accion','accion',4.5,'Texto del botón principal'),('sobre_accion','presionada',4.5,'Texto del botón presionado'),('sobre_acento_suave','acento_suave',4.5,'Texto sobre ámbar suave'),('sobre_acento','acento',4.5,'Texto sobre ámbar fuerte'),('error','superficie',4.5,'Texto de error sobre superficie'),('error','error_suave',4.5,'Texto de error sobre fondo de error'),('exito','superficie',4.5,'Texto de éxito sobre superficie'),('exito','exito_suave',4.5,'Texto de éxito sobre fondo de éxito'),('borde_fuerte','superficie',3,'Borde de campo sobre superficie'),('foco','fondo',3,'Anillo de foco sobre fondo'),('accion','superficie',3,'Contorno del segmento actual de la barra de progreso (borde) sobre superficie')]
rows=[]
for tema,t in (('Claro',claro),('Oscuro',oscuro)):
    for a,b,m,u in pares:
        r=cr(t[a],t[b]); rows.append(dict(tema=tema,uso=u,texto=t[a],fondo=t[b],ratio=round(r,2),minimo=m,ok=r>=m))
json.dump(rows,open('contraste-resultados.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
# Solo informativo: el relleno ambar del segmento, sin su borde
print('Relleno ambar del segmento sobre superficie clara (sin borde):',round(cr(claro['acento'],claro['superficie']),2))
for r in rows: print(r['tema'],r['uso'],r['ratio'],'OK' if r['ok'] else 'FALLA')
# v1 generic palette from prompt 1 v1
v1=dict(bg='#FFFFFF',text='#111827',muted='#9CA3AF',primary='#2563EB',onprimary='#FFFFFF',accent='#F59E0B',danger='#EF4444',success='#22C55E',dbg='#0F172A',dtext='#F1F5F9',dprimary='#3B82F6',dmuted='#64748B')
print('--v1')
for a,b in [('text','bg'),('muted','bg'),('onprimary','primary'),('accent','bg'),('onprimary','accent'),('danger','bg'),('success','bg'),('dtext','dbg'),('dprimary','dbg'),('dmuted','dbg'),('onprimary','dprimary')]:
    print(a,b,round(cr(v1[a],v1[b]),2))
