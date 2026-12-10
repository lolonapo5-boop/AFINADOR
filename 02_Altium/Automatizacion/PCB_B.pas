var
    Board : IPCB_Board;
    Sheet : ISch_Document;
    Report : TStringList;

function FindNet(NetName : String) : IPCB_Net;
var It : IPCB_BoardIterator; N : IPCB_Net;
begin
    Result := nil;
    It := Board.BoardIterator_Create;
    It.AddFilter_ObjectSet(MkSet(eNetObject));
    It.AddFilter_LayerSet(AllLayers);
    It.AddFilter_Method(eProcessAll);
    N := It.FirstPCBObject;
    while N <> nil do begin
        if N.Name = NetName then begin Result := N; Break; end;
        N := It.NextPCBObject;
    end;
    Board.BoardIterator_Destroy(It);
    if Result = nil then begin
        N := PCBServer.PCBObjectFactory(eNetObject, eNoDimension, eCreate_Default);
        N.Name := NetName;
        Board.AddPCBObject(N);
        Result := N;
    end;
end;

procedure PlacePart(Ref, Footprint, LibraryName, PinNets : String; X, Y : Double; Bottom : Boolean);
var
    It : IPCB_BoardIterator;
    Comp : IPCB_Component;
    Pads : IPCB_GroupIterator;
    Pad : IPCB_Pad;
    Nets : TStringList;
    NetName : String;
    Sit : ISch_Iterator;
    Symbol : ISch_Component;
begin
    It := Board.BoardIterator_Create;
    It.AddFilter_ObjectSet(MkSet(eComponentObject));
    It.AddFilter_LayerSet(AllLayers);
    It.AddFilter_Method(eProcessAll);
    Comp := It.FirstPCBObject;
    while Comp <> nil do begin
        if Comp.Name.Text = Ref then Break;
        Comp := It.NextPCBObject;
    end;
    Board.BoardIterator_Destroy(It);
    if Comp = nil then begin
        Comp := PCBServer.PCBObjectFactory(eComponentObject, eNoDimension, eCreate_Default);
        Comp.Board := Board;
        if not Comp.LoadFromLibrary('FileName=C:\REPOSITORIOS\AFINADOR\02_Altium\Libreria_TRST6\Huellas\' + LibraryName + '|Footprint=' + Footprint) then begin
            Report.Add('ERROR huella ' + Ref); Exit;
        end;
        Board.AddPCBObject(Comp);
        Comp.Name.Text := Ref;
        if Bottom then Comp.FlipComponent;
    end;
    Comp.X := MMsToCoord(50 + X);
    Comp.Y := MMsToCoord(50 + Y);
    Comp.SourceDesignator := Ref;
    Sit := Sheet.SchIterator_Create;
    Sit.AddFilter_ObjectSet(MkSet(eSchComponent));
    Symbol := Sit.FirstSchObject;
    while Symbol <> nil do begin
        if Symbol.Designator.Text = Ref then begin
            Comp.SourceUniqueId := Symbol.UniqueId;
            Comp.SourceLibReference := Symbol.LibReference;
            Comp.Comment.Text := Symbol.Comment.Text;
            Break;
        end;
        Symbol := Sit.NextSchObject;
    end;
    Sheet.SchIterator_Destroy(Sit);
    Nets := TStringList.Create;
    Nets.Delimiter := ';';
    Nets.DelimitedText := PinNets;
    Pads := Comp.GroupIterator_Create;
    Pads.AddFilter_ObjectSet(MkSet(ePadObject));
    Pad := Pads.FirstPCBObject;
    while Pad <> nil do begin
        NetName := Nets.Values[Pad.Name];
        if (NetName <> '') and (NetName <> 'NC') then Pad.Net := FindNet(NetName);
        Report.Add(Ref + '.' + Pad.Name + '=' + NetName);
        Pad := Pads.NextPCBObject;
    end;
    Comp.GroupIterator_Destroy(Pads);
    Nets.Free;
end;

procedure Vertex(Index : Integer; X, Y : Double);
var Seg : TPolySegment;
begin
    Seg := Board.BoardOutline.Segments[Index];
    Seg.Kind := ePolySegmentLine;
    Seg.vx := MMsToCoord(50 + X);
    Seg.vy := MMsToCoord(50 + Y);
    Board.BoardOutline.Segments[Index] := Seg;
end;

procedure Hole(X, Y, Diameter : Double);
var Pad : IPCB_Pad;
begin
    Pad := PCBServer.PCBObjectFactory(ePadObject, eNoDimension, eCreate_Default);
    Pad.X := MMsToCoord(50 + X);
    Pad.Y := MMsToCoord(50 + Y);
    Pad.Layer := eMultiLayer;
    Pad.Name := '';
    Pad.HoleSize := MMsToCoord(Diameter);
    Pad.TopXSize := MMsToCoord(Diameter);
    Pad.TopYSize := MMsToCoord(Diameter);
    Pad.MidXSize := MMsToCoord(Diameter);
    Pad.MidYSize := MMsToCoord(Diameter);
    Pad.BotXSize := MMsToCoord(Diameter);
    Pad.BotYSize := MMsToCoord(Diameter);
    Pad.Plated := False;
    Board.AddPCBObject(Pad);
end;

procedure PrepararB;
var Doc : IServerDocument;
begin
    Report := TStringList.Create;
    Sheet := SchServer.GetSchDocumentByPath('C:\REPOSITORIOS\AFINADOR\02_Altium\B\TRST6_Jack.SchDoc');
    if Sheet = nil then begin ShowMessage('Abrir primero SchDoc B'); Exit; end;
    Doc := Client.OpenDocument('PCB', 'C:\REPOSITORIOS\AFINADOR\02_Altium\B\TRST6_Jack.PcbDoc');
    Client.ShowDocument(Doc);
    Board := PCBServer.GetCurrentPCBBoard;
    PCBServer.PreProcess;
    Board.XOrigin := MMsToCoord(50);
    Board.YOrigin := MMsToCoord(50);
    Board.BoardOutline.PointCount := 4;
    Vertex(0, 0, 0); Vertex(1, 0, 25.2); Vertex(2, 29, 25.2); Vertex(3, 29, 0); Vertex(4, 0, 0);
    Board.BoardOutline.SetState_xSizeySize;
    Board.UpdateBoardOutline;
    PlacePart('J101', 'NMJ4HFD2_TR', 'TRST6_Local.PcbLib', '1=B_TIP;2=NC;3=GND;4=B_DET', 0, 15, False);
    PlacePart('RV101', '0402', '0402.PcbLib', '1=B_TIP;2=GND', 17.05, 4.5, True);
    PlacePart('RV102', '0402', '0402.PcbLib', '1=B_DET;2=GND', 4.35, 21, True);
    PlacePart('W101', 'PIN_CABLE_0.7', 'PIN_CABLE.Pcblib', '1=B_TIP', 23, 8, True);
    PlacePart('W102', 'PIN_CABLE_0.7', 'PIN_CABLE.Pcblib', '1=GND', 23, 12, True);
    PlacePart('W103', 'PIN_CABLE_0.7', 'PIN_CABLE.Pcblib', '1=B_DET', 23, 16, True);
    Hole(26.5, 22, 2.3); Hole(26.5, 3, 2.3);
    PCBServer.PostProcess;
    Board.GraphicalView_ZoomRedraw;
    Doc.DoFileSave('');
    Report.SaveToFile('C:\REPOSITORIOS\AFINADOR\02_Altium\B\GeneracionPCB.txt');
    Report.Free;
    ShowMessage('B: PCB poblado, revisar contorno y redes');
end;
