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
        if (BoardName='A') and (C.Name.Text='C19') then begin C.X:=MMsToCoord(81); C.Y:=MMsToCoord(75); end;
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
