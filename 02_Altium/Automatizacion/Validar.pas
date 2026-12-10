procedure CheckProject(Path, Folder : String);
var P : IProject; D : IDocument; N : INet; Pin : INetItem;
    I,J : Integer; R : TStringList;
begin
    R := TStringList.Create;
    P := GetWorkspace.DM_OpenProject(Path, True);
    P.DM_Compile;
    D := P.DM_DocumentFlattened;
    if D = nil then begin ShowMessage('No compiled document '+Path); Exit; end;
    R.Add('Components='+IntToStr(D.DM_ComponentCount));
    R.Add('Nets='+IntToStr(D.DM_NetCount));
    for I := 0 to D.DM_NetCount - 1 do begin
        N := D.DM_Nets(I);
        for J := 0 to N.DM_PinCount - 1 do begin
            Pin := N.DM_Pins(J);
            R.Add(Pin.DM_PhysicalPartDesignator+'.'+Pin.DM_PinNumber+'='+N.DM_NetName);
        end;
    end;
    R.SaveToFile(Folder+'\Netlist_compilada.txt'); R.Free;
end;

procedure CheckBoard(Path, Folder : String);
var Doc : IServerDocument; B : IPCB_Board; It : IPCB_BoardIterator;
    C : IPCB_Component; Pads : IPCB_GroupIterator; P : IPCB_Pad;
    R : TStringList; NetName : String; Rect : TCoordRect;
begin
    Doc := Client.OpenDocument('PCB', Path); Client.ShowDocument(Doc);
    B := PCBServer.GetCurrentPCBBoard;
    R := TStringList.Create;
    It := B.BoardIterator_Create;
    It.AddFilter_ObjectSet(MkSet(eComponentObject));
    It.AddFilter_LayerSet(AllLayers); It.AddFilter_Method(eProcessAll);
    C := It.FirstPCBObject;
    while C <> nil do begin
        Rect := C.BoundingRectangleNoNameComment;
        R.Add('PART;'+C.Name.Text+';'+IntToStr(C.Layer)+';'+FloatToStr(CoordToMMs(Rect.Left)-50)+';'+FloatToStr(CoordToMMs(Rect.Bottom)-50)+';'+FloatToStr(CoordToMMs(Rect.Right)-50)+';'+FloatToStr(CoordToMMs(Rect.Top)-50));
        Pads := C.GroupIterator_Create; Pads.AddFilter_ObjectSet(MkSet(ePadObject));
        P := Pads.FirstPCBObject;
        while P <> nil do begin
            NetName := ''; if P.Net <> nil then NetName := P.Net.Name;
            R.Add('PAD;'+C.Name.Text+'.'+P.Name+';'+NetName+';'+FloatToStr(CoordToMMs(P.X)-50)+';'+FloatToStr(CoordToMMs(P.Y)-50)+';'+FloatToStr(CoordToMMs(P.TopXSize))+';'+FloatToStr(CoordToMMs(P.TopYSize))+';'+FloatToStr(CoordToMMs(P.HoleSize)));
            P := Pads.NextPCBObject;
        end;
        C.GroupIterator_Destroy(Pads);
        C := It.NextPCBObject;
    end;
    B.BoardIterator_Destroy(It);
    R.SaveToFile(Folder+'\PCB_audit.csv'); R.Free;
    Doc.DoFileSave('');
end;

procedure PrepararB;
begin
    CheckProject('C:\REPOSITORIOS\AFINADOR\02_Altium\A\TRST6_Main.PrjPcb','C:\REPOSITORIOS\AFINADOR\02_Altium\A');
    CheckProject('C:\REPOSITORIOS\AFINADOR\02_Altium\B\TRST6_Jack.PrjPcb','C:\REPOSITORIOS\AFINADOR\02_Altium\B');
    CheckBoard('C:\REPOSITORIOS\AFINADOR\02_Altium\A\TRST6_Main.PcbDoc','C:\REPOSITORIOS\AFINADOR\02_Altium\A');
    CheckBoard('C:\REPOSITORIOS\AFINADOR\02_Altium\B\TRST6_Jack.PcbDoc','C:\REPOSITORIOS\AFINADOR\02_Altium\B');
    ShowMessage('Auditoria exportada');
end;

