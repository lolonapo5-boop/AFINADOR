from libdata import *
from collections import Counter,defaultdict
import csv,html,math
out=pathlib.Path('output/TRST6_R03')
ec=out/'Electronica';ec.mkdir(exist_ok=True)
pcs={};nets=defaultdict(list);local={};warnings=[]
G='GND';V='V33'
def part(ref,value,key,pair,info='',custom=None):
 assert ref not in pcs
 board='B' if section=='B1' else 'A'
 if custom:
  sy,fp=custom;src='PROYECTO';path='TRST6_Local.SchLib';foot='TRST6_Local.PcbLib';steps='—';mpn=value
 elif key=='TLV9062':
  sy='TLV9062';fp='SOIC8';src='COMBINAR';path=r'SchLibraries\Circuitos Integrados\TLV9062.Schlib';foot=rows['LMV358Q3MAX/NOPB_SOIC8']['Footprint Path'];mpn='TLV9062IDR'
  pin=pins(path,sy);pad,steps=pads(foot,fp)
 else:
  row=rows[key];sy=row['Library Ref'];fp=row['Footprint Ref'];path=row['Library Path'];foot=row['Footprint Path'];mpn=row.get('Manufacturer Part Number') or value;src='DBLib'
  pin,(pad,steps)=extract(row)
 pairs={}
 for i,item in enumerate(pair.split(),1):
  fields=item.split(':');num=str(i) if len(fields)<3 else fields[0];name=fields[-2] if len(fields)>1 else num;net=fields[-1]
  assert num not in pairs
  pairs[num]=(name,net)
  if net!='NC':nets[(board,net)].append(ref+'-'+num)
 if not custom:
  if set(pin)!=set(pairs) or set(pad)!=set(pairs):warnings.append((ref,key,pin,pad,pairs))
  local[sy,fp]=[pin,pad,steps]
 pcs[ref]=dict(ref=ref,board=board,section=section,val=value,key=key,sy=sy,fp=fp,mpn=mpn,src=src,path=path,foot=foot,steps=steps,pins=pairs,info=info)
def r(n,v,a,b,info=''):
 part('R'+str(n),v,'RES0603_'+v+('_5%' if v=='0R' else '_1%'),a+' '+b,info)
def cap(n,v,a,b='GND',info=''):
 key={'10u':'0805_10uF_16V_X5R','4u7':'0805_4.7uF_10V_X7R','100n':'0603_100nF_X7R','12p':'0603_12pF_NP0','1u':'0603_1uF_25V_X7R','220n':'0603_220nF_50V_X7R','68n':'0603_68nF_X7R','1n':'0603_1nF_X7R','10n':'0603_10nF_X7R','3n3':'0603_3300pF_C0G'}[v]
 part('C'+str(n),v+'F','CAP'+key,a+' '+b,info)
def wire(n,s,net,info):
 part(n,s,'PIN_1_CABLE_0.7mm',net,info)
def custom(ref,val,sy,fp,p,desc):part(ref,val,sy,p,desc,(sy,fp))
section='A1'
part('J1','BAT 2P','MOLEX_53398_HEADER_2POS','POS:BAT_RAW NEG:GND','PicoBlade 1,25. Dos AAA en serie.')
part('F1','0,5 A','PTC_500mA_16V_1210','BAT_RAW BAT_F','PTC rearmable en el positivo.')
part('Q1','Si2333CDS','SI2333CDS_SOT23','G:GND D:BAT_F S:VBAT','Numeración de AltiumLib. Ver equivalencia física.')
custom('SW1','JS102011SAQN','SW_SPDT_JS','JS102011SAQN_TR','OFF:OFF_R COM:RUN ON:VBAT','Centro al pin EN. C&K, vista superior de montaje.')
r(1,'1K','OFF_R',G,'Evita corto en transición');r(2,'1M','RUN',G,'EN definido durante conmutación')
custom('U1','TPS63031DSKR','TPS63031','DSK0010A_TR','VOUT:V33 L2:SW_L2 PGND:GND L1:SW_L1 VIN:VBAT EN:RUN PS_SYNC:VBAT VINA:VBAT GND:GND FB:V33 EP:GND','3,3 V fijo. Pad térmico numerado 11.')
part('L1','1,5 uH','IND2520_1.5uH_2.1A','SW_L1 SW_L2','1269AS-H-1R5M=P2. Lazo mínimo.')
cap(1,'10u','VBAT',G,'Junto a U1.5');cap(2,'100n','VBAT',G,'Junto a U1.8');cap(3,'10u',V);cap(4,'10u',V)
r(3,'100K','RUN','BAT_ADC');r(4,'100K','BAT_ADC',G);cap(5,'100n','BAT_ADC')
section='A2'
names='VBAT PC13 PC14 PC15 PH0_OSCIN PH1_OSCOUT NRST VSSA VDDA PA0 PA1 PA2 PA3 PA4 PA5 PA6 PA7 PB0 PB1 PB2 PB10 VCAP1 VSS VDD PB12 PB13 PB14 PB15 PA8 PA9 PA10 PA11 PA12 PA13 VSS VDD PA14 PA15 PB3 PB4 PB5 PB6 PB7 BOOT0 PB8 PB9 VSS VDD EP'.split()
signals='V33 NC NC NC XIN XOUT NRST GND AV33 MIC_ADC IN_ADC BAT_ADC NC NC NC PWM_OUT NC AMP_EN DET BOOT1 NC VCAP GND V33 KEY_MODE KEY_SET KEY_MINUS KEY_PLUS OLED_RST NC NC NC NC SWDIO GND V33 SWCLK NC NC NC NC SCL SDA BOOT0 KEY_TAP KEY_GO GND V33 GND'.split()
assert len(names)==len(signals)==49
custom('U2','STM32F401CCU6','STM32F401CCU6','UFQFPN48_7X7_TR',' '.join(n+':'+s for n,s in zip(names,signals)),'Pad inferior 49 a GND. Solo VCAP1.')
for j,k in enumerate([24,36,48,1],6):cap(j,'100n',V,G,'U2.'+str(k))
cap(10,'4u7',V);cap(11,'4u7','VCAP',G,'Cerámico, solo U2.22')
r(5,'10R',V,'AV33');cap(12,'100n','AV33');cap(13,'1u','AV33')
part('Y1','8 MHz','XTAL_8M_NX8045GB','XIN XOUT','CL 8 pF. NX8045GB.')
cap(14,'12p','XIN');cap(15,'12p','XOUT')
r(6,'10K','BOOT0',G);r(7,'10K','BOOT1',G);r(8,'10K',V,'NRST');cap(16,'100n','NRST')
part('J2','SWD 5P','HEADER_5POS_2MM','VTREF:V33 DIO:SWDIO CLK:SWCLK GND:GND RST:NRST','Solo orificios, pines de prueba removibles. No alimentar desde el programador.')
section='A3'
part('U3','TLV9062IDR','TLV9062','OUTA:VM INA-:VM INA+:MID V-:GND INB+:MIC_BIAS INB-:MIC_FB1 OUTB:MIC_PRE V+:V33','A seguidor de referencia. B primera ganancia.')
part('U4','TLV9062IDR','TLV9062','OUTA:MIC_OUT INA-:MIC_FB2 INA+:MIC_PRE V-:GND INB+:IN_BIAS INB-:IN_OUT OUTB:IN_OUT V+:V33','A segunda ganancia. B seguidor de instrumento.')
cap(17,'100n',V,G,'U3.8');cap(18,'100n',V,G,'U4.8');cap(19,'4u7',V)
r(9,'10K',V,'MID');r(10,'10K','MID',G);cap(20,'10u','MID')
custom('MK1','CMC-9745-44P','ELECTRET','CMC9745_TR','POS:MIC_RAW NEG:GND','Terminal negativo unido a carcasa. Ver vista inferior.')
r(11,'100R',V,'MIC_V');cap(21,'10u','MIC_V');r(12,'2K2','MIC_V','MIC_RAW')
cap(22,'220n','MIC_RAW','MIC_BIAS');r(13,'47K','MIC_BIAS','VM')
r(14,'1K','MIC_FB1','VM');r(15,'20K','MIC_PRE','MIC_FB1');cap(23,'1n','MIC_PRE','MIC_FB1')
r(16,'10K','MIC_FB2','VM');r(17,'39K','MIC_OUT','MIC_FB2')
r(18,'1K','MIC_OUT','MIC_ADC');cap(24,'68n','MIC_ADC')
section='A4'
part('J3','IN 3P','MOLEX_53398_HEADER_3POS','T:IN_RAW S:GND SN:DET_RAW','W1 desde B. Pin 2 entre señal y detección.')
r(19,'10K','IN_RAW','IN_LIM');cap(25,'100n','IN_LIM','IN_BIAS');r(20,'1M','IN_BIAS','VM')
part('D1','BAV199','BAV199','A:GND MID:IN_BIAS K:V33','Numeración local SOT23. Unión central física 3.')
r(21,'1K','IN_OUT','IN_ADC');cap(26,'68n','IN_ADC')
r(22,'1K','DET_RAW','DET');r(23,'47K',V,'DET');cap(27,'100n','DET')
section='A5'
for j,(pin,net) in enumerate(zip(['VCC','GND','DIN','CLK','CS','DC','RST'],[V,G,'SDA','SCL',G,G,'OLED_RST']),1):wire('W'+str(j),'OLED '+pin,net,'Cable de fábrica, extremo H1/P1.'+str(j))
cap(28,'10u',V,G,'En W1 y W2');cap(29,'100n',V,G,'Junto a W1');r(24,'10K',V,'OLED_RST')
for i,(n,k) in enumerate(zip(['MODE','SET','MINUS','PLUS','TAP','GO'],['MODO','AJUSTE','MENOS','MAS','TAP','INICIO'])):
 sig='KEY_'+n
 part('SW'+str(2+i),k,'TACTILE_SWITCH',sig+' '+sig+' GND GND','TL1105AF160Q. 1–2 comunes, 3–4 comunes.')
 r(25+i,'10K',V,sig)
section='A6'
r(31,'2K2','PWM_OUT','LP1');cap(30,'10n','LP1');r(32,'2K2','LP1','LP2');cap(31,'10n','LP2')
cap(32,'3n3','LP2','AC_P');r(33,'150K','AC_P','AMP_P');cap(33,'3n3',G,'AC_N');r(34,'150K','AC_N','AMP_N')
r(35,'100K','AMP_EN',G)
custom('U5','TPA2005D1DGNR','TPA2005D1','DGN0008G_TR','nSHDN:AMP_EN NC:NC IN+:AMP_P IN-:AMP_N OUT+:SPK_P VDD:V33 GND:GND OUT-:SPK_N EP:GND','Pad inferior 9 a GND. Salida en puente.')
cap(34,'100n',V,G,'U5.6');cap(35,'1u',V,G,'U5.6');cap(36,'10u',V,G,'Reserva local')
part('J4','SPK 2P','JST_PH_S2B-PH-K-S','POS:SPK_P NEG:SPK_N','JST PH 2 mm. Solo parlante CMS-2207-18SP.')
section='B1'
custom('J101','NMJ4HFD2','NMJ4HFD2','NMJ4HFD2_TR','1:T:B_TIP 2:TN:NC 3:S:GND 4:SN:B_DET','Normal de manga para detectar plug. T y TN no se unen externamente.')
part('RV101','V5.5MLA0402NR','VAR0402_5V5','B_TIP GND','MLV bidireccional junto a T.')
part('RV102','V5.5MLA0402NR','VAR0402_5V5','B_DET GND','MLV junto a SN.')
wire('W101','A J3.1','B_TIP','Punta del plug');wire('W102','A J3.2',G,'Manga');wire('W103','A J3.3','B_DET','Normal de manga')
print('partes',len(pcs),'redes',len(nets),'pines',sum(len(a['pins']) for a in pcs.values()),Counter(x['src'] for x in pcs.values()))
print('avisos',warnings,'solos',[k for k,a in nets.items() if len(a)<2])
