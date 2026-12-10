$ErrorActionPreference = 'Stop'
$out = (Resolve-Path '.').Path + '\output\ELECOM_IT412_Server_Deployment_Assessment.pptx'
$cover = (Resolve-Path '.').Path + '\.codex_build\cover.png'
# Native editable PowerPoint shapes and text
$ppt = New-Object -ComObject PowerPoint.Application
$ppt.Visible = [Microsoft.Office.Core.MsoTriState]::msoTrue
$pres = $ppt.Presentations.Add()
$pres.PageSetup.SlideSize = 16 # ppSlideSizeOnScreen16x9
$W=960.0; $H=540.0
$navy=0x2A170B; $deep=0x21140A; $teal=0x9BA917; $amber=0x58B8F0; $white=0xFFFFFF; $ink=0x243446; $muted=0x657486; $pale=0xF4F7FA; $line=0xDCE4EA; $red=0x3939C0
function rgb([int]$r,[int]$g,[int]$b){ return $r + ($g -shl 8) + ($b -shl 16) }
$navy=rgb 11 23 42; $deep=rgb 7 17 32; $teal=rgb 23 169 155; $amber=rgb 242 177 61; $white=rgb 255 255 255; $ink=rgb 36 52 70; $muted=rgb 101 116 134; $pale=rgb 244 247 250; $line=rgb 220 228 234; $red=rgb 192 0 0
function addRect($s,[double]$x,[double]$y,[double]$w,[double]$h,[int]$fill,[int]$radius=0){
 $typ=if($radius){5}else{1}; $sh=$s.Shapes.AddShape($typ,$x,$y,$w,$h); $sh.Fill.ForeColor.RGB=$fill; $sh.Line.Visible=0; return $sh
}
function addLine($s,[double]$x1,[double]$y1,[double]$x2,[double]$y2,[int]$color,[double]$width=1){$sh=$s.Shapes.AddLine($x1,$y1,$x2,$y2);$sh.Line.ForeColor.RGB=$color;$sh.Line.Weight=$width;return $sh}
function addText($s,[string]$txt,[double]$x,[double]$y,[double]$w,[double]$h,[double]$size,[int]$color,[bool]$bold=$false,[string]$font='Aptos',[int]$align=1){
 $sh=$s.Shapes.AddTextbox(1,$x,$y,$w,$h); $sh.TextFrame.MarginLeft=0;$sh.TextFrame.MarginRight=0;$sh.TextFrame.MarginTop=0;$sh.TextFrame.MarginBottom=0;$sh.TextFrame.WordWrap=-1;$sh.TextFrame.AutoSize=0
 $tr=$sh.TextFrame.TextRange;$tr.Text=$txt;$tr.Font.Name=$font;$tr.Font.Size=$size;$tr.Font.Bold=$bold;$tr.Font.Color.RGB=$color;$tr.ParagraphFormat.Alignment=$align;$tr.ParagraphFormat.SpaceAfter=3
 return $sh
}
function addBase([string]$title,[string]$section,[int]$page){
 $s=$pres.Slides.Add($pres.Slides.Count+1,12);$s.Background.Fill.ForeColor.RGB=$pale
 addRect $s 0 0 10 $H $teal
 addText $s $section.ToUpper() 44 25 600 18 10 $teal $true
 addText $s $title 44 49 870 48 27 $navy $true
 addLine $s 44 106 916 106 $line 1
 addText $s 'ELECOM  |  IT412 SYSTEM ADMINISTRATION AND MAINTENANCE' 44 510 760 14 8 $muted $false
 addText $s ([string]$page) 890 508 26 18 9 $muted $false 'Aptos' 3
 return $s
}
function addBullet($s,[string]$title,[string]$body,[double]$x,[double]$y,[double]$w,[double]$h,[int]$accent=$teal){
 addRect $s $x $y 4 $h $accent
 addText $s $title ($x+16) $y ($w-16) 22 15 $navy $true
 addText $s $body ($x+16) ($y+26) ($w-18) ($h-26) 12.5 $ink $false
}
function addNote($s,[string]$txt){try{$np=$s.NotesPage;$ph=$np.Shapes.Placeholders(2);$ph.TextFrame.TextRange.Text=$txt}catch{}}
# Slide 1 cover
$s=$pres.Slides.Add(1,12);$s.Background.Fill.ForeColor.RGB=$navy
# Editable technical illustration on the right, composed of shapes
addRect $s 612 76 277 358 $deep 1
# cloud/network motif
addRect $s 674 112 151 52 (rgb 16 43 64) 1
addText $s 'CAMPUS CLOUD' 689 130 120 18 10 $white $true
# server stack
foreach($i in 0..2){$yy=196+($i*54);addRect $s 646 $yy 199 42 (rgb 24 43 63) 1; addRect $s 659 ($yy+13) 8 8 $teal 1;addRect $s 677 ($yy+13) 137 4 (rgb 70 92 111) 1;addRect $s 677 ($yy+23) 106 4 (rgb 70 92 111) 1}
# phone
addRect $s 811 319 55 92 (rgb 28 54 75) 1;addRect $s 817 328 43 67 (rgb 234 244 245) 1;addText $s 'VOTE' 826 336 28 12 8 $teal $true;addRect $s 824 355 28 4 $teal 1;addRect $s 824 365 24 4 (rgb 174 192 203) 1;addRect $s 824 375 29 4 (rgb 174 192 203) 1
addLine $s 750 164 750 190 $teal 2;addLine $s 750 297 811 347 $teal 2
addText $s 'FINAL PERFORMANCE INTEGRATION TASK' 58 62 500 20 11 $teal $true
addText $s 'ELECOM server\ndeployment assessment' 58 113 520 118 34 $white $true
addText $s 'System administration, security, monitoring, and recovery' 60 250 490 46 18 (rgb 204 218 230) $false
addLine $s 60 323 525 323 (rgb 57 82 104) 1
addText $s 'IT412  ·  System Administration and Maintenance' 60 345 500 22 13 $white $true
addText $s 'BSIT-4A  |  1st Semester, S.Y. 2026–2027' 60 374 500 22 12 (rgb 176 194 208) $false
addText $s 'Prepared by Redjan Phil S. Visitacion, Kurt Collin Clint Mabalod, Lollaine Guill J. Puerte, and Von Jushua Peje' 60 425 515 42 10.5 (rgb 176 194 208) $false
addText $s 'December 4, 2026' 60 482 300 18 10 (rgb 176 194 208) $false
addNote $s 'Opening: This presentation assesses the existing ELECOM deployment and the operational evidence available from the earlier recovery session. Several current checks still need to be performed before presenting them as verified.'
# Slide 2
$s=addBase 'ELECOM connects election management and student voting' 'Project overview' 2
addText $s 'One deployed system, two user experiences, and a shared backend' 44 119 820 26 15 $muted
addBullet $s 'Web management portal' 'Administrators manage election activity, candidacy applications, supporting documents, election information, and student support.' 52 168 405 108
addBullet $s 'Flutter mobile app' 'Students view election information, submit candidacy applications, and vote.' 490 168 405 108 $amber
addBullet $s 'Django application layer' 'Authenticates requests, applies application logic, and connects the web portal and mobile API to PostgreSQL.' 52 302 405 108
addBullet $s 'Operations scope' 'This PIT focuses on hosting, service health, database integration, access controls, monitoring, backups, and maintenance.' 490 302 405 108 $amber
addRect $s 52 436 843 44 (rgb 228 240 240) 1
addText $s 'Presentation focus: server administration and maintenance, not a tour of every app feature' 68 450 810 20 13 $navy $true
addNote $s 'Sources: ELECOM Server Deployment Assessment and Maintenance Report, sections 1–2; IT412 Final PIT brief, sections I–V.'
# Slide 3 architecture
$s=addBase 'Requests pass through Nginx and Gunicorn to PostgreSQL' 'Deployment architecture' 3
addText $s 'Main application path' 52 127 300 22 14 $muted $true
$nodes=@(@{x=54;t='CLIENT';b='Browser or\nFlutter app';c=(rgb 227 240 246)},@{x=273;t='NGINX';b='HTTPS, static files,\nreverse proxy';c=(rgb 224 243 241)},@{x=492;t='GUNICORN';b='Django on\n127.0.0.1:8000';c=(rgb 224 243 241)},@{x=711;t='POSTGRESQL';b='Election and app\ndata';c=(rgb 240 235 222)})
foreach($n in $nodes){addRect $s $n.x 184 184 128 $n.c 1;addText $s $n.t ($n.x+14) 203 156 20 12 $navy $true;addText $s $n.b ($n.x+14) 238 156 54 13 $ink $false}
foreach($x in @(238,457,676)){ $ln=addLine $s $x 248 ($x+29) 248 $teal 2;$ln.Line.EndArrowheadStyle=3 }
addRect $s 54 357 842 91 (rgb 234 239 245) 1
addText $s 'Separate administration path' 72 373 260 20 13 $navy $true
addText $s 'CloudBeaver runs in Docker and is reverse-proxied by Nginx at elecom-db.duckdns.org. Access uses Nginx Basic Authentication plus a separate CloudBeaver login. PostgreSQL and CloudBeaver ports were not intended for public exposure.' 72 400 790 39 12 $ink $false
addNote $s 'Sources: ELECOM report, section 2; earlier recovery configuration notes in the supplied report. CloudBeaver is an administrative interface, separate from the regular application request flow.'
# Slide 4 web verification
$s=addBase 'Earlier recovery confirmed web access; repeat the checks now' 'Web server and application' 4
addBullet $s 'Observed in the earlier recovery session' 'The HTTPS login page and administrator dashboard loaded. This shows the web app and backend communicated at that time.' 52 139 408 122
addBullet $s 'Configured delivery path' 'Nginx terminates HTTPS and serves collected static files. It forwards backend requests to Gunicorn, which runs Django as the elecom service account.' 492 139 404 122
addBullet $s 'Service configuration' 'Gunicorn uses one worker and two threads, binds to localhost, and restarts after failure under systemd.' 52 291 408 92 $amber
addBullet $s 'Evidence to capture for this presentation' 'Open the deployed URL, show current Nginx and Gunicorn status, and record the time of the check.' 492 291 404 92 $amber
addRect $s 52 418 844 49 (rgb 252 239 218) 1
addText $s 'CURRENT STATUS: availability and service state need a fresh check before submission' 69 434 812 19 12 $red $true
addNote $s 'Sources: ELECOM report, section 3. Current availability is not established by the earlier recovery screenshot. Presenter should perform and document a fresh check.'
# Slide 5 DB
$s=addBase 'Database access worked during recovery, but active settings need confirmation' 'Database integration' 5
addBullet $s 'Database platform' 'PostgreSQL 16. The intended application database is elecom_db, using the dedicated elecom_user account.' 52 138 405 102
addBullet $s 'Prior observed evidence' 'The administrator dashboard displayed restored records and CloudBeaver displayed database tables during recovery.' 490 138 405 102 $amber
addBullet $s 'Open configuration question' 'An earlier inspection found a mismatch between intended environment values and active Django settings. Confirm the effective database name, username, and host without exposing secrets.' 52 273 405 126 $red
addBullet $s 'Safe demonstration' 'Show a read-only database-dependent view or a non-production test record operation. Explain how Django reads or updates PostgreSQL records.' 490 273 405 126
addRect $s 52 423 843 45 (rgb 252 239 218) 1
addText $s 'Do not display passwords, private configuration, or modify live election data during the demo' 68 438 811 20 12 $red $true
addNote $s 'Sources: ELECOM report, section 4; IT412 Final PIT brief, Task 3 and Important Reminders. The effective database username and host remain unresolved in the supplied report.'
# Slide 6 security
$s=addBase 'Several access controls are configured; verify hardening gaps' 'Security and access control' 6
addText $s 'IN PLACE ACCORDING TO THE REPORT' 52 135 400 19 11 $teal $true
addText $s 'HTTPS certificates configured for both domains\nGunicorn runs under a dedicated elecom account\nGunicorn and PostgreSQL listeners are private\nRestricted database login and Docker bridge rule\nPrivate backend .env permissions\nCloudBeaver protected by two separate logins; anonymous access off' 58 171 398 222 14 $ink $false
addLine $s 478 136 478 414 $line 1
addText $s 'RECOMMENDED CHECKS' 510 135 380 19 11 $amber $true
addText $s 'Verify firewall rules and public port exposure\nReview Django HTTPS proxy, secure-cookie, and HSTS settings\nConfirm certificate renewal and SSH access controls\nReview database privileges and patch status\nSet up protected off-server backups and test restoration\nConfirm rotation of any previously exposed service credential' 516 171 380 222 14 $ink $false
addRect $s 52 431 843 43 (rgb 228 240 240) 1
addText $s 'A successful login alone does not prove that the deployment is fully hardened' 68 445 810 19 12 $navy $true
addNote $s 'Sources: ELECOM report, section 5. These controls are reported as configured. Current validation of firewall, certificate renewal, Django security headers/cookies, privileges, and credential rotation is outstanding.'
# Slide 7 monitoring
$s=addBase 'The 1-vCPU, 1-GB host leaves limited headroom for heavy tasks' 'Monitoring and troubleshooting' 7
addRect $s 52 139 364 251 $navy 1
addText $s 'RESOURCE PROFILE AT SETUP' 74 164 300 20 11 $teal $true
addText $s '1 vCPU' 74 202 145 38 25 $white $true
addText $s '1 GB RAM' 228 202 150 38 25 $white $true
addLine $s 74 252 388 252 (rgb 68 94 117) 1
addText $s '2 GB swap was configured. CloudBeaver received memory limits. Sustained concurrent performance has not been established, especially for face verification or other intensive work.' 74 275 314 94 13 (rgb 223 233 241) $false
addText $s 'HEALTH CHECKS' 464 143 375 20 11 $teal $true
addText $s 'Nginx, Gunicorn, PostgreSQL, and CloudBeaver status\nCPU load, memory, swap, and disk space\nApplication and web server logs\nHTTPS certificate validity and backup results' 464 178 420 124 14 $ink $false
addText $s 'TROUBLESHOOTING EXAMPLE' 464 327 400 20 11 $amber $true
addText $s 'Python 3.10 could not meet the project Django requirement. The environment moved to Python 3.12, dependencies installed, and the web app later loaded. Check runtime requirements before changing production.' 464 359 420 82 12.5 $ink $false
addNote $s 'Sources: ELECOM report, section 6. Prior Python runtime remediation is a completed historical example; current resource readings and sustained performance are not supplied.'
# Slide 8 backup recovery
$s=addBase 'Back up the full deployment and test recovery away from production' 'Backup and recovery' 8
$items=@(@{x=52;t='DATABASE';b='PostgreSQL dump\nVerify completion\nStore off-server'},@{x=268;t='APPLICATION';b='Source and deployment version\nUploads and external assets'},@{x=484;t='CONFIGURATION';b='Private settings\nNginx and Gunicorn files'},@{x=700;t='ADMIN TOOL';b='CloudBeaver workspace\nOptional settings backup'})
foreach($it in $items){addRect $s $it.x 149 191 137 (rgb 231 239 245) 1;addText $s $it.t ($it.x+14) 168 163 19 11 $teal $true;addText $s $it.b ($it.x+14) 205 163 64 12.5 $ink $false}
addText $s 'Recovery principles' 52 321 330 22 15 $navy $true
addText $s 'Keep an independently stored copy. Git does not replace database, configuration, or upload backups. Demonstrate restoration with a non-production file, database, or isolated environment. Never delete production files or alter live records for the demo.' 52 354 842 66 13.5 $ink $false
addRect $s 52 436 843 39 (rgb 252 239 218) 1
addText $s 'Earlier database import was observed; current scheduled off-server backups and restore tests remain unverified' 66 448 810 18 11.5 $red $true
addNote $s 'Sources: ELECOM report, section 7; IT412 Final PIT brief, Task 6 and safety reminder. The report does not establish a current scheduled backup or isolated restore result.'
# Slide 9 maintenance
$s=addBase 'Use a recurring maintenance rhythm and record the evidence' 'Preventive maintenance plan' 9
$freq=@(@{y=143;d='DAILY';a='Check availability, failures, disk space, and backup results. Create a database backup and protected off-server copy.'},@{y=215;d='WEEKLY';a='Review logs, resource use, and failed access attempts.'},@{y=275;d='MONTHLY';a='Review accounts, privileges, firewall rules, and updates. Run an isolated restoration test.'},@{y=347;d='BEFORE DEPLOY';a='Create a backup; review code changes, dependencies, and migrations.'},@{y=419;d='AFTER DEPLOY';a='Verify user access, services, database operations, and static files.'})
foreach($f in $freq){addRect $s 52 $f.y 126 48 $navy 1;addText $s $f.d 64 ($f.y+15) 104 18 10 $white $true;addText $s $f.a 200 ($f.y+6) 680 38 12.5 $ink $false;addLine $s 200 ($f.y+52) 895 ($f.y+52) $line 1}
addNote $s 'Source: ELECOM report, section 7. The schedule is proposed and should be described as a plan until the group has implemented it and recorded supporting evidence.'
# Slide 10 demo checklist
$s=addBase 'Demonstrate the four scored areas with current, safe evidence' 'Final PIT demonstration' 10
$cols=@(@{x=52;t='01  WEB SERVER';b='Open deployed URL\nShow Nginx and Gunicorn status\nExplain static files and proxy flow'},@{x=268;t='02  DATABASE';b='Name PostgreSQL and database\nShow sanitized active settings\nProve a safe data-dependent operation'},@{x=484;t='03  INTEGRATION';b='Trace a request to Django\nExplain the PostgreSQL read/update\nShow an app view backed by data'},@{x=700;t='04  DOCUMENTATION';b='Show security controls\nPresent monitoring and recovery plan\nCall out items still awaiting evidence'})
foreach($c in $cols){addRect $s $c.x 153 191 188 (rgb 231 239 245) 1;addText $s $c.t ($c.x+13) 171 167 30 10.5 $teal $true;addText $s $c.b ($c.x+13) 221 166 98 12 $ink $false}
addText $s 'Before presenting' 52 373 250 20 14 $navy $true
addText $s 'Refresh current service and HTTPS checks. Resolve the effective database host/user discrepancy. Capture monitoring readings. Prepare a sanitized screen view and an isolated recovery example if available. Ensure every member can explain their part.' 52 404 843 60 13 $ink $false
addNote $s 'Sources: IT412 Final PIT brief, rubric and reminders; ELECOM report, sections 3–7. The four rubric lines are web verification, database configuration, integration, and documentation/presentation, each scored up to 10 points.'
# Save and render to QA images
$pres.SaveAs($out,24)
$pres.Export((Resolve-Path '.').Path + '\.codex_build\render','PNG',1280,720)
$pres.Close();$ppt.Quit()
[System.Runtime.InteropServices.Marshal]::ReleaseComObject($pres)|Out-Null
[System.Runtime.InteropServices.Marshal]::ReleaseComObject($ppt)|Out-Null
Write-Output "Created $out"
