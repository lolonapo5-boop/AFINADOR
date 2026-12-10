procedure PrepararB;
var D : IServerDocument;
begin
    PCBServer.PostProcess;
    D:=Client.GetDocumentByPath('C:\REPOSITORIOS\AFINADOR\02_Altium\A\TRST6_Main.PcbDoc');
    if D<>nil then begin Client.ShowDocument(D); D.DoFileSave(''); end;
    D:=Client.GetDocumentByPath('C:\REPOSITORIOS\AFINADOR\02_Altium\B\TRST6_Jack.PcbDoc');
    if D<>nil then begin Client.ShowDocument(D); D.DoFileSave(''); end;
    ShowMessage('Guardado solicitado para ambos PCB');
end;
