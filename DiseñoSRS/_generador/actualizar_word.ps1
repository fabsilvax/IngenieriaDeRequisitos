# Abre un .docx en Word, actualiza el índice y los campos, aplica Poppins a los estilos del índice,
# guarda y exporta a PDF junto al .docx.  Uso: powershell -File actualizar_word.ps1 "<ruta.docx>"
param([string]$Ruta)
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $doc = $word.Documents.Open($Ruta)
    foreach ($nivel in -20, -21) {           # wdStyleTOC1, wdStyleTOC2
        $st = $doc.Styles.Item($nivel)
        $st.Font.Name = 'Poppins'
        $st.Font.Size = 10
        $st.ParagraphFormat.SpaceAfter = 2
        $st.ParagraphFormat.SpaceBefore = 0
    }
    $doc.Styles.Item(-21).Font.Size = 9
    foreach ($toc in $doc.TablesOfContents) { $toc.Update() }
    $doc.Fields.Update() | Out-Null
    foreach ($toc in $doc.TablesOfContents) { $toc.UpdatePageNumbers() }
    $doc.Save()
    $pdf = [System.IO.Path]::ChangeExtension($Ruta, '.pdf')
    $doc.ExportAsFixedFormat($pdf, 17)       # wdExportFormatPDF
    Write-Output "Paginas: $($doc.ComputeStatistics(2))"
    Write-Output "PDF: $pdf"
    $doc.Close()
} finally {
    $word.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null
}
