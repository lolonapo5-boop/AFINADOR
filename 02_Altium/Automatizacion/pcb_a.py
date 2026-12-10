"""Generate initial native PCB A placement; verification/adjustment required."""
import runpy
from pathlib import Path
data=runpy.run_path(str(Path(__file__).with_name('generar.py')))
ROOT, OUT, index, pins, quote = (data[k] for k in ('ROOT','OUT','index','pins','quote'))
base=(OUT/'PCB_B.pas').read_text().split('procedure PrepararB;')[0]
base=base.replace("Report.Add(Ref + '.' + Pad.Name + '=' + NetName);", "Report.Add(Ref + '.' + Pad.Name + '=' + NetName + ';X=' + FloatToStr(CoordToMMs(Pad.X)-50) + ';Y=' + FloatToStr(CoordToMMs(Pad.Y)-50));")
pos={
 'SW1':(102,65.25), 'MK1':(10,25),
 'J1':(106,8),'F1':(102,18),'Q1':(98,20),'R1':(98,24),'R2':(98,28),
 'U1':(96,55),'L1':(96,59),'C1':(92,55),'C2':(92,52),'C3':(100,55),'C4':(100,52),
 'R3':(90,48),'R4':(90,45),'C5':(94,45),
 'U2':(62,43),'C6':(56,40),'C7':(59,37),'C8':(68,40),'C9':(65,49),
 'C10':(58,49),'C11':(68,46),'R5':(56,46),'C12':(53,46),'C13':(53,49),
 'Y1':(62,54),'C14':(57,54),'C15':(67,54),
 'R6':(70,36),'R7':(70,39),'R8':(70,49),'C16':(74,49),'J2':(76,58),
 'U3':(24,23),'U4':(40,34),'C17':(24,28),'C18':(40,39),'C19':(29,25),
 'R9':(30,21),'R10':(30,18),'C20':(26,18),
 'R11':(14,28),'C21':(18,28),'R12':(18,25),'C22':(18,22),'R13':(18,19),
 'R14':(23,17),'R15':(23,20),'C23':(27,21),'R16':(36,30),'R17':(40,29),
 'R18':(45,35),'C24':(48,35),
 'J3':(26,40),'R19':(29,36),'C25':(32,36),'R20':(32,33),'D1':(35,34),
 'R21':(45,39),'C26':(48,39),'R22':(29,43),'R23':(33,43),'C27':(37,43),
 'C28':(82,21),'C29':(82,24),'R24':(85,24),'R30':(85,21),
 'R31':(83,35),'C30':(83,38),'R32':(87,35),'C31':(87,38),
 'C32':(91,35),'R33':(95,35),'C33':(91,31),'R34':(95,31),'R35':(99,31),
 'U5':(103,35),'C34':(103,40),'C35':(107,40),'C36':(111,40),'J4':(110,29)
}
for i,x in enumerate([8,28,48,68,88,109],2): pos['SW'+str(i)]=(x,13)
for i,x in enumerate([28,48,68,88,109],25): pos['R'+str(i)]=(x,19)
for i in range(1,8): pos['W'+str(i)]=(66+(i-1)*2.54,23)
lines=[base, '''procedure PrepararB;
var Doc : IServerDocument;
begin
    Report := TStringList.Create;
    Sheet := SchServer.GetSchDocumentByPath('SCHEMATIC');
    if Sheet = nil then begin ShowMessage('Abrir SchDoc A'); Exit; end;
    Doc := CreateNewDocumentFromDocumentKind('PCB');
    Client.ShowDocument(Doc); Board := PCBServer.GetCurrentPCBBoard;
    PCBServer.PreProcess;
    Board.XOrigin := MMsToCoord(50); Board.YOrigin := MMsToCoord(50);
    Board.BoardOutline.PointCount := 6;
    Vertex(0,22,67); Vertex(1,118,67); Vertex(2,118,0);
    Vertex(3,0,0); Vertex(4,0,33); Vertex(5,22,33); Vertex(6,22,67);
    Board.BoardOutline.SetState_xSizeySize; Board.UpdateBoardOutline;
'''.replace('SCHEMATIC',str(ROOT/'02_Altium/A/TRST6_Main.SchDoc'))]
for item in index:
    if item['Placa']!='A': continue
    ref=item['Ref']; x,y=pos[ref]
    pp=[p for p in pins if p['PCB']=='A' and p['Ref']==ref]
    nets=';'.join(p['Pad AD']+'='+p['Red'] for p in pp)
    top=ref.startswith('SW') or ref=='MK1'
    lines.append(f'    PlacePart({quote(ref)}, {quote(item["Footprint"])}, {quote(item["PcbLib"])}, {quote(nets)}, {x}, {y}, {str(not top)});')
for x,y in [(25,62),(114,62),(4,3),(58,3),(114,3)]:lines.append(f'    Hole({x},{y},2.3);')
for x,y in [(31.25,61),(31.25,28.5),(86.75,61),(86.75,28.5)]:lines.append(f'    Hole({x},{y},2.8);')
lines += ['    PCBServer.PostProcess; Board.GraphicalView_ZoomRedraw;',f'    Doc.SetFileName({quote(ROOT/"02_Altium/A/TRST6_Main.PcbDoc")});',"    Doc.DoFileSave('');",f'    Report.SaveToFile({quote(ROOT/"02_Altium/A/GeneracionPCB.txt")});',"    Report.Free; ShowMessage('A: PCB generado, pendiente validar');",'end;']
(OUT/'PCB_A.pas').write_text('\n'.join(lines),encoding='ascii')
(OUT/'TRST6.pas').write_text('\n'.join(lines),encoding='ascii')
print('PCB A script generated: 100 footprints, 9 mounting holes.')
