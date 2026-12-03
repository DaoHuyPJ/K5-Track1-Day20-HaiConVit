$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$summary = Get-Content -Raw -Encoding UTF8 (Join-Path $PSScriptRoot 'tong-hop.json') | ConvertFrom-Json
$bitmap = New-Object System.Drawing.Bitmap 1500, 1650
$g = [System.Drawing.Graphics]::FromImage($bitmap)
$g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
$g.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::ClearTypeGridFit
$ink = [System.Drawing.Brushes]::MidnightBlue
$blue = [System.Drawing.Brushes]::SteelBlue
$purple = [System.Drawing.Brushes]::MediumPurple
$white = [System.Drawing.Brushes]::White
$muted = [System.Drawing.Brushes]::SlateGray
$pale = [System.Drawing.Brushes]::AliceBlue
$fTitle = New-Object System.Drawing.Font('Segoe UI', 24, [System.Drawing.FontStyle]::Bold)
$fH = New-Object System.Drawing.Font('Segoe UI', 16, [System.Drawing.FontStyle]::Bold)
$fSmall = New-Object System.Drawing.Font('Segoe UI', 10)
$fBody = New-Object System.Drawing.Font('Segoe UI', 11)
$fNum = New-Object System.Drawing.Font('Segoe UI', 23, [System.Drawing.FontStyle]::Bold)
function Label([string]$text,[single]$x,[single]$y,[single]$w,[single]$h,$font,$brush) {
  $rect = New-Object System.Drawing.RectangleF($x,$y,$w,$h)
  $g.DrawString($text,$font,$brush,$rect)
}
function Pct([int]$a,[int]$b) { if ($b -eq 0) { return '—' }; return ('{0:N1}%' -f (100*$a/$b)) }
function DrawCard([string]$title,[string]$value,[string]$detail,[int]$x,[int]$y) {
  $g.FillRectangle($white,$x,$y,455,132)
  Label $title ($x+16) ($y+12) 420 28 $fBody $muted
  Label $value ($x+16) ($y+37) 420 50 $fNum $blue
  Label $detail ($x+16) ($y+91) 420 34 $fSmall $ink
}
function Bar([string]$label,[int]$count,[int]$total,[int]$x,[int]$y,$brush) {
  Label $label $x $y 110 25 $fSmall $ink
  $g.FillRectangle($pale,($x+110),($y+5),205,11)
  if ($total -gt 0) { $g.FillRectangle($brush,($x+110),($y+5),[int](205*$count/$total),11) }
  Label ([string]$count) ($x+325) $y 55 25 $fSmall $ink
}
$g.Clear([System.Drawing.Color]::FromArgb(240,244,248))
Label 'PRECLASS · PRODUCT METRICS' 45 25 1000 30 $fSmall $blue
Label 'Chặng 2 · Hiểu việc học trước lớp' 45 52 1200 45 $fTitle $ink
Label '17–30/11/2026 · 317 người hoạt động · 2.089 tài khoản sau lọc · giờ Việt Nam' 45 105 1400 30 $fBody $muted
$g.FillRectangle([System.Drawing.Brushes]::LemonChiffon,45,140,1410,74)
Label 'Viết Sổ là outcome hành vi gần đúng được đề xuất, chưa chứng minh hiểu. Nhận xét lần 2 chỉ là hành vi tương tác.' 60 151 1380 55 $fBody $ink
Label 'A. Tổng quan' 45 232 700 35 $fH $ink
DrawCard 'Người có ≥1 video đạt 90%' (Pct $summary.video_users $summary.active) "$($summary.video_users)/$($summary.active) người hoạt động" 45 275
DrawCard 'Người có tin chat' (Pct $summary.chat_users $summary.active) "$($summary.chat_users)/$($summary.active) người; gồm tin bấm nút" 522 275
DrawCard 'Người viết ý trong Sổ' (Pct $summary.writers $summary.active) "$($summary.writers)/$($summary.active) người; outcome hành vi gần đúng" 999 275
DrawCard 'Nhờ nhận xét lần 2' (Pct $summary.reviewed_twice $summary.reviewed_once) "$($summary.reviewed_twice)/$($summary.reviewed_once) ý có lần 1; hành vi tương tác" 45 423
DrawCard 'Retention tuần sau' (Pct $summary.cohort_week1_return $summary.cohort_week0) "$($summary.cohort_week1_return)/$($summary.cohort_week0) người; cohort 16–22/11" 522 423
DrawCard 'Phản hồi Snoop >5 giây' (Pct $summary.slow_over_5s $summary.latency_n) "$($summary.slow_over_5s)/$($summary.latency_n) câu Snoop có độ trễ" 999 423
Label "Activation proxy: $($summary.activated)/$($summary.activation_cohort) người đạt ≥90% một video trong 7 ngày từ hoạt động đầu tiên quan sát được." 45 568 1400 35 $fSmall $ink
Label 'B. Ba tính năng' 45 613 700 35 $fH $ink
$g.FillRectangle($white,45,655,455,575); $g.FillRectangle($white,522,655,455,575); $g.FillRectangle($white,999,655,455,575)
Label 'Video · điểm phát cuối' 60 671 425 30 $fH $ink
Label 'Phân bố điểm cuối đoạn phát cuối cùng trong kỳ, trên 1.967 cặp. Có thể tiếp tục ngoài kỳ.' 60 712 420 65 $fSmall $muted
$y=785
foreach($r in $summary.video_last_bins) { Bar $r.label $r.count $summary.pairs 60 $y $blue; $y+=42 }
Bar 'Không có đoạn' $summary.video_without_segments $summary.pairs 60 $y $muted
Label '821 cặp không có đoạn phát. 816/1.967 cặp có độ phủ ≥90%; đoạn lặp được gộp.' 60 1128 415 70 $fSmall $ink
Label 'Chat · vị trí đang phát' 537 671 415 30 $fH $ink
Label '582 tin theo giây trong video, gồm tin bấm nút. Không nối mã chat trực tiếp với mã video.' 537 712 415 65 $fSmall $muted
$y=785
foreach($r in $summary.positions) { Bar $r.label $r.count $summary.chat_messages 537 $y $purple; $y+=42 }
Bar 'Thiếu vị trí' $summary.positions_missing $summary.chat_messages 537 $y $muted
Label '98 tin thiếu vị trí. Biểu đồ không biểu thị tỷ lệ độ dài video.' 537 1050 410 60 $fSmall $ink
Label 'Sổ · người theo ngày' 1014 671 415 30 $fH $ink
Label 'Viết: ngày tạo ý ở chế độ viết. Nhận xét lại: lần ≥2, không khẳng định đã sửa.' 1014 712 415 60 $fSmall $muted
Label 'Ngày             Mở          Viết       Nhận xét lại' 1014 775 420 28 $fSmall $blue
$y=806
foreach($d in $summary.notebook_daily) {
  Label ("{0}               {1,-6}       {2,-6}       {3}" -f $d.date.Substring(5),$d.open,$d.write,$d.repeat) 1014 $y 415 22 $fSmall $ink
  $y+=26
}
Label 'C. Phân nhóm thăm dò' 45 1255 900 35 $fH $ink
$g.FillRectangle($white,45,1296,1410,225)
Label 'Nhóm' 62 1311 490 30 $fBody $blue
Label 'Người' 560 1311 90 30 $fBody $blue
Label '% / 317' 660 1311 110 30 $fBody $blue
Label 'Video ≥90%' 802 1311 150 30 $fBody $blue
Label 'Có chat' 1008 1311 130 30 $fBody $blue
Label 'Viết Sổ' 1200 1311 130 30 $fBody $blue
$y=1352
foreach($row in $summary.groups) {
  Label $row.name 62 $y 490 32 $fBody $ink
  Label ([string]$row.people) 560 $y 90 32 $fBody $ink
  Label (Pct $row.people $summary.active) 660 $y 100 32 $fBody $ink
  Label "$($row.video)/$($row.people)" 802 $y 150 32 $fBody $ink
  Label "$($row.chat)/$($row.people)" 1008 $y 130 32 $fBody $ink
  Label "$($row.write)/$($row.people)" 1200 $y 130 32 $fBody $ink
  $y+=40
}
Label 'Chỉ là nhóm thăm dò; chat và Sổ đã dùng để chia nhóm. Chưa xác định pro user hay độ sâu học tập.' 62 1481 1350 30 $fSmall $muted
Label 'Nguồn: 01–08 của lab. Chủ đã kiểm tay 10 cặp; nhóm đã đồng ý luật đo và cách lọc.' 45 1545 1400 40 $fSmall $muted
$bitmap.Save((Join-Path $PSScriptRoot 'dashboard.png'),[System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $bitmap.Dispose()
Write-Output 'Đã tạo work/dashboard/dashboard.png từ bảng tổng hợp.'
