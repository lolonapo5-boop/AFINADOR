procedure FixBoard(Path, Folder, BoardName : String);
var D:IServerDocument; B:IPCB_Board; It:IPCB_BoardIterator;
    C:IPCB_Component; N:IPCB_Net; Rule:IPCB_Rule;
    HR:IPCB_MaxMinHoleSizeConstraint; CR:IPCB_ComponentClearanceConstraint;
    P,NextP:IPCB_Pad; Seen:TStringList; Key:String; Found:Boolean;
begin
    D:=Client.OpenDocument('PCB',Path); Client.ShowDocument(D); B:=PCBServer.GetCurrentPCBBoard;
    PCBServer.PreProcess;
    It:=B.BoardIterator_Create; It.AddFilter_ObjectSet(MkSet(eComponentObject)); It.AddFilter_LayerSet(AllLayers); It.AddFilter_Method(eProcessAll);
    C:=It.FirstPCBObject;
    while C<>nil do begin
        C.CommentOn:=False;
        if BoardName='A' then begin
 if C.Name.Text='C19' then begin C.X:=MMsToCoord(81);C.Y:=MMsToCoord(77);end;
 if C.Name.Text='C23' then begin C.X:=MMsToCoord(80);C.Y:=MMsToCoord(71);end;
 if C.Name.Text='C14' then begin C.X:=MMsToCoord(108);C.Y:=MMsToCoord(100);end;
 if C.Name.Text='C15' then begin C.X:=MMsToCoord(116);C.Y:=MMsToCoord(100);end;
 if C.Name.Text='R7' then C.Y:=MMsToCoord(87);
 if C.Name.Text='R25' then begin C.X:=MMsToCoord(81);C.Y:=MMsToCoord(66);end;
 if C.Name.Text='C29' then C.Y:=MMsToCoord(77);
 if C.Name.Text='J1' then C.X:=MMsToCoord(169);
end;
        C:=It.NextPCBObject;
    end;
    B.BoardIterator_Destroy(It);
    Seen:=TStringList.Create;
    It:=B.BoardIterator_Create; It.AddFilter_ObjectSet(MkSet(ePadObject)); It.AddFilter_LayerSet(AllLayers); It.AddFilter_Method(eProcessAll);
    P:=It.FirstPCBObject;
    while P<>nil do begin
        NextP:=It.NextPCBObject;
        if (not P.InComponent) and (not P.Plated) then begin
            Key:=IntToStr(P.X)+';'+IntToStr(P.Y)+';'+IntToStr(P.HoleSize);
            if Seen.IndexOf(Key)>=0 then B.RemovePCBObject(P) else Seen.Add(Key);
        end;
        P:=NextP;
    end;
    B.BoardIterator_Destroy(It); Seen.Free;
    It:=B.BoardIterator_Create; It.AddFilter_ObjectSet(MkSet(eRuleObject)); It.AddFilter_LayerSet(AllLayers); It.AddFilter_Method(eProcessAll);
    Found:=False; Rule:=It.FirstPCBObject;
    while Rule<>nil do begin
        if Rule.RuleKind=eRule_MaxMinHoleSize then begin HR:=Rule; HR.MaxLimit:=MMsToCoord(3); end;
        if Rule.Name='TRST6_Componentes' then Found:=True;
        Rule:=It.NextPCBObject;
    end;
    B.BoardIterator_Destroy(It);
    if not Found then begin
    CR:=PCBServer.PCBRuleFactory(eRule_ComponentClearance);
    CR.Name:='TRST6_Componentes'; CR.Scope1Expression:='All'; CR.Scope2Expression:='All'; CR.Gap:=MMsToCoord(0.25); CR.VerticalGap:=MMsToCoord(0.25); B.AddPCBObject(CR);
    end;
    PCBServer.PostProcess;
    It:=B.BoardIterator_Create; It.AddFilter_ObjectSet(MkSet(eNetObject)); It.AddFilter_LayerSet(AllLayers); It.AddFilter_Method(eProcessAll);
    N:=It.FirstPCBObject;
    while N<>nil do begin N.Rebuild; N.ConnectivelyInvalidate; B.CleanNet(N); N.ShowNetConnects; N:=It.NextPCBObject; end;
    B.BoardIterator_Destroy(It); B.ConnectivelyValidateNets;
    B.GraphicalView_ZoomRedraw; D.DoFileSave('');
    B.RunBatchDesignRuleCheck(Folder+'\DRC_previo.html',0,False,False);
end;
procedure Ejecutar;
var L:TStringList;
begin
 L:=TStringList.Create;L.Add('Inicio');L.SaveToFile('C:\Repositorios\AFINADOR\tmp\control_final.txt');
 FixBoard('C:\Repositorios\AFINADOR\02_Altium\B\TRST6_Jack.PcbDoc','C:\Repositorios\AFINADOR\02_Altium\B','B');
 FixBoard('C:\Repositorios\AFINADOR\02_Altium\A\TRST6_Main.PcbDoc','C:\Repositorios\AFINADOR\02_Altium\A','A');
 L.Add('Terminado');L.SaveToFile('C:\Repositorios\AFINADOR\tmp\control_final.txt');L.Free;
end;
