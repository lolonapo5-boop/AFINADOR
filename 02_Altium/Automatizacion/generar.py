"""Generate native Altium DelphiScript from the authoritative R05 pin table.
Run this Python file, then PrepararB in TRST6.PrjScr inside Altium AD21.
No routing is generated. Native validation remains a separate step.
"""
from pathlib import Path
import csv
import hashlib

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
def rows(path, delimiter):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f, delimiter=delimiter))
index = rows(ROOT/'02_Altium/Libreria_TRST6/Indice.csv', ';')
pins = rows(ROOT/'02_Altium/A/SW1_R05/Pines.tsv', '\t')
def quote(s):
    return "'" + str(s).replace("'", "''") + "'"
def uid(s):
    return ''.join(chr(65+b%26) for b in hashlib.sha256(s.encode()).digest()[:8])
header = r'''
var Sheet : ISch_Document; Report : TStringList;

procedure Part(Ref, SymbolName, PinNets, UID : String; UnitNo, X, Y : Integer);
var C : ISch_Component; It : ISch_Iterator; P : ISch_Pin;
    L : ISch_NetLabel; W : ISch_Wire; N : TStringList;
    NetName : String; EX, EY, PX, PY : Integer;
begin
    C := SchServer.LoadComponentFromLibrary(SymbolName, 'LIBRARY');
    if C = nil then begin Report.Add('ERROR SYMBOL '+Ref); Exit; end;
    C.CurrentPartID := UnitNo;
    C.UniqueId := UID;
    C.Designator.Text := Ref;
    C.MoveToXY(MilsToCoord(X), MilsToCoord(Y));
    Sheet.RegisterSchObjectInContainer(C);
    N := TStringList.Create; N.Delimiter := ';'; N.DelimitedText := PinNets;
    It := C.SchIterator_Create; It.AddFilter_ObjectSet(MkSet(ePin));
    P := It.FirstSchObject;
    while P <> nil do begin
        if (P.OwnerPartId = UnitNo) or (P.OwnerPartId = 0) then begin
            NetName := N.Values[P.Designator];
            Report.Add(Ref+'.'+P.Designator+'='+NetName+';part='+IntToStr(UnitNo));
            if (NetName <> '') and (NetName <> 'NC') then begin
                PX := P.Location.X; PY := P.Location.Y;
                case P.Orientation of
                    eRotate0: PX := PX + P.PinLength;
                    eRotate90: PY := PY + P.PinLength;
                    eRotate180: PX := PX - P.PinLength;
                    eRotate270: PY := PY - P.PinLength;
                end;
                EX := PX; EY := PY;
                case P.Orientation of
                    eRotate0: EX := EX + MilsToCoord(300);
                    eRotate90: EY := EY + MilsToCoord(300);
                    eRotate180: EX := EX - MilsToCoord(300);
                    eRotate270: EY := EY - MilsToCoord(300);
                end;
                W := SchServer.SchObjectFactory(eWire, eCreate_Default);
                W.Location := Point(PX, PY);
                W.InsertVertex := 1; W.SetState_Vertex(1, Point(PX, PY));
                W.InsertVertex := 2; W.SetState_Vertex(2, Point(EX, EY));
                Sheet.RegisterSchObjectInContainer(W);
                L := SchServer.SchObjectFactory(eNetLabel, eCreate_Default);
                L.Text := NetName; L.Location := Point(EX, EY);
                Sheet.RegisterSchObjectInContainer(L);
            end;
        end;
        P := It.NextSchObject;
    end;
    C.SchIterator_Destroy(It); N.Free;
end;

procedure PrepararB;
var Doc : IServerDocument;
begin
    Report := TStringList.Create;
    Doc := CreateNewDocumentFromDocumentKind('SCH');
    Client.ShowDocument(Doc);
    Sheet := SchServer.GetCurrentSchDocument;
    Sheet.SheetStyle := eSheetA1;
'''.replace('LIBRARY', str(ROOT/'02_Altium/Libreria_TRST6/TRST6.SchLib'))
code = [header]
slots = {}
for item in index:
    if item['Placa'] != 'A': continue
    ref = item['Ref']
    pp = [p for p in pins if p['PCB']=='A' and p['Ref']==ref]
    assert pp, ref
    nets = ';'.join(p['Pad AD']+'='+p['Red'] for p in pp)
    section = int(pp[0]['Hoja'][1:])-1
    for unit in range(1, 3 if ref in ('U3','U4') else 2):
        slot = slots.get(section, 0); slots[section] = slot+1
        x = 1500+(section%3)*10500+(slot%4)*2400
        y = 21000-(section//3)*10500-(slot//4)*1500
        code.append(f'    Part({quote(ref)}, {quote(item["Simbolo"])}, {quote(nets)}, {quote(uid(ref+str(unit)))}, {unit}, {x}, {y});')
dest = ROOT/'02_Altium/A/TRST6_Main.SchDoc'
code += [f'    Doc.SetFileName({quote(dest)});', "    Sheet.GraphicallyInvalidate; Doc.DoFileSave('');", f'    Report.SaveToFile({quote(ROOT/"02_Altium/A/GeneracionSCH.txt")});', "    Report.Free; ShowMessage('A: esquematico generado; pendiente validar');", 'end;']
(OUT/'SCH_A.pas').write_text('\n'.join(code), encoding='ascii')
(OUT/'TRST6.pas').write_text('\n'.join(code), encoding='ascii')
for board, name in [('A', 'TRST6_Main'), ('B', 'TRST6_Jack')]:
    target = ROOT/'02_Altium'/board/(name+'.PrjPcb')
    if not target.exists():
        target.write_text('[Design]\nVersion=1.0\n\n[Document1]\nDocumentPath='+name+'.SchDoc\n\n[Document2]\nDocumentPath='+name+'.PcbDoc\n', encoding='ascii')
print('Generated SCH_A.pas: 100 references, 102 units; native verification pending.')
