"""Repair native electrical endpoints, preserving component IDs and placement."""
from pathlib import Path
import csv
ROOT=Path(__file__).resolve().parents[2]; OUT=Path(__file__).resolve().parent
with (ROOT/'02_Altium/A/SW1_R05/Pines.tsv').open(encoding='utf-8-sig') as f: pins=list(csv.DictReader(f,delimiter='\t'))
template=r'''
procedure Repair(Path, BoardName : String);
var D : IServerDocument; S : ISch_Document; It, PI : ISch_Iterator;
    O, NextO : ISch_BasicContainer; C : ISch_Component; P : ISch_Pin;
    W : ISch_Wire; L : ISch_NetLabel; NoE : ISch_NoERC;
    N : TStringList; NetName : String; PX,PY,EX,EY : Integer;
begin
    D:=Client.OpenDocument('SCH',Path); Client.ShowDocument(D);
    S:=SchServer.GetCurrentSchDocument;
    It:=S.SchIterator_Create; It.AddFilter_ObjectSet(MkSet(eWire,eNetLabel,eNoERC));
    O:=It.FirstSchObject;
    while O<>nil do begin
        NextO:=It.NextSchObject; S.UnRegisterSchObjectFromContainer(O); O:=NextO;
    end;
    S.SchIterator_Destroy(It);
    It:=S.SchIterator_Create; It.AddFilter_ObjectSet(MkSet(eSchComponent)); C:=It.FirstSchObject;
    while C<>nil do begin
        PLACEMENT
        N:=TStringList.Create; N.Delimiter:=';';
        MAPS
        PI:=C.SchIterator_Create; PI.AddFilter_ObjectSet(MkSet(ePin)); P:=PI.FirstSchObject;
        while P<>nil do begin
            if (P.OwnerPartId=C.CurrentPartID) or (P.OwnerPartId=0) then begin
                NetName:=N.Values[P.Designator]; PX:=P.Location.X; PY:=P.Location.Y;
                case P.Orientation of
                    eRotate0:PX:=PX+P.PinLength;
                    eRotate90:PY:=PY+P.PinLength;
                    eRotate180:PX:=PX-P.PinLength;
                    eRotate270:PY:=PY-P.PinLength;
                end;
                if NetName='NC' then begin
                    NoE:=SchServer.SchObjectFactory(eNoERC,eCreate_Default);
                    NoE.Location:=Point(PX,PY); S.RegisterSchObjectInContainer(NoE);
                end else if NetName<>'' then begin
                    EX:=PX; EY:=PY;
                    case P.Orientation of
                        eRotate0:EX:=EX+MilsToCoord(300);
                        eRotate90:EY:=EY+MilsToCoord(300);
                        eRotate180:EX:=EX-MilsToCoord(300);
                        eRotate270:EY:=EY-MilsToCoord(300);
                    end;
                    W:=SchServer.SchObjectFactory(eWire,eCreate_Default);
                    W.Location:=Point(PX,PY);
                    W.InsertVertex:=1; W.SetState_Vertex(1,Point(PX,PY));
                    W.InsertVertex:=2; W.SetState_Vertex(2,Point(EX,EY)); S.RegisterSchObjectInContainer(W);
                    L:=SchServer.SchObjectFactory(eNetLabel,eCreate_Default);
                    L.Text:=NetName; L.Location:=Point(EX,EY);
                    S.RegisterSchObjectInContainer(L);
                    SchServer.RobotManager.SendMessage(S.I_ObjectAddress,c_BroadCast,SCHM_PrimitiveRegistration,W.I_ObjectAddress);
                    SchServer.RobotManager.SendMessage(S.I_ObjectAddress,c_BroadCast,SCHM_PrimitiveRegistration,L.I_ObjectAddress);
                end;
            end;
            P:=PI.NextSchObject;
        end;
        C.SchIterator_Destroy(PI); N.Free; C:=It.NextSchObject;
    end;
    S.SchIterator_Destroy(It); S.GraphicallyInvalidate; D.DoFileSave('');
end;
'''
maps=[]
for board in ('A','B'):
    refs=list(dict.fromkeys(p['Ref'] for p in pins if p['PCB']==board))
    for ref in refs:
        net=';'.join(p['Pad AD']+'='+p['Red'] for p in pins if p['PCB']==board and p['Ref']==ref)
        maps.append(f"if (BoardName='{board}') and (C.Designator.Text='{ref}') then N.DelimitedText:='{net}';")
digital=list(dict.fromkeys(p['Ref'] for p in pins if p['PCB']=='A' and p['Hoja']=='A2' and p['Ref']!='U2'))
placement=["if (BoardName='A') and (C.Designator.Text='U2') then C.MoveToXY(MilsToCoord(12000),MilsToCoord(17000));"]
for i,ref in enumerate(digital):
    x=16500+(i%2)*3000; y=21000-(i//2)*1000
    placement.append(f"if (BoardName='A') and (C.Designator.Text='{ref}') then C.MoveToXY(MilsToCoord({x}),MilsToCoord({y}));")
code=template.replace('MAPS','\n        '.join(maps)).replace('PLACEMENT','\n        '.join(placement))
audit=(OUT/'Validar.pas').read_text().split('procedure PrepararB;')[0]
code+=audit+(OUT/'AjustarPCB.pas').read_text()+"\nprocedure PrepararB;\nbegin\n"
for board,name in [('A','TRST6_Main'),('B','TRST6_Jack')]:
    folder=ROOT/'02_Altium'/board
    code+=f"    Repair('{folder/name}.SchDoc','{board}');\n    CheckProject('{folder/name}.PrjPcb','{folder}');\n"
    code+=f"    FixBoard('{folder/name}.PcbDoc','{folder}','{board}');\n    CheckBoard('{folder/name}.PcbDoc','{folder}');\n"
code+="    ShowMessage('Esquemas corregidos y netlists exportadas');\nend;\n"
(OUT/'RepararSCH.pas').write_text(code,encoding='ascii'); (OUT/'TRST6.pas').write_text(code,encoding='ascii')
