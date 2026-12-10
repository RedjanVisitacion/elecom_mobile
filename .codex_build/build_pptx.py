import zipfile, os, html
from pathlib import Path
from xml.etree.ElementTree import Element, SubElement, tostring

OUT=Path('output/ELECOM_IT412_Server_Deployment_Assessment.pptx')
OUT.parent.mkdir(exist_ok=True)
W,H=12192000,6858000
EMU=914400
NAVY='0B172A'; DEEP='071120'; TEAL='17A99B'; AMBER='F2B13D'; WHITE='FFFFFF'; INK='243446'; MUTED='657486'; PALE='F4F7FA'; LINE='DCE4EA'; RED='C00000'; LIGHT='E7EFF5'; SOFT='E4F0F0'
slides=[]
def S(title,section,items,source='Source: ELECOM Server Deployment Assessment and Maintenance Report; IT412 Final PIT brief.'):
 slides.append((title,section,items,source))
# items tuple: text,x,y,w,h,size,color,bold,fill(optional),kind(optional)
def text(t,x,y,w,h,size=16,color=INK,bold=False): return (t,x,y,w,h,size,color,bold,None,'text')
def box(t,x,y,w,h,size=14,color=INK,bold=False,fill=LIGHT): return (t,x,y,w,h,size,color,bold,fill,'box')
# cover represented with shapes and native title
slides.append(('ELECOM server deployment assessment','FINAL PERFORMANCE INTEGRATION TASK',[
 box('CAMPUS CLOUD',7.60,1.00,2.10,.55,11,WHITE,True,'102B40'),
 box('SERVER 01  DJANGO',7.25,2.05,2.70,.50,11,WHITE,True,'182B3F'),
 box('SERVER 02  POSTGRESQL',7.25,2.70,2.70,.50,11,WHITE,True,'182B3F'),
 box('SERVER 03  ADMIN TOOLS',7.25,3.35,2.70,.50,11,WHITE,True,'182B3F'),
 box('MOBILE VOTING APP',9.45,4.40,2.70,.54,11,WHITE,True,'18364B'),
 text('System administration, security, monitoring, and recovery',.82,3.48,5.95,.58,18,'CCD9E6',False),
 text('IT412, System Administration and Maintenance',.82,4.48,6.00,.32,13,WHITE,True),
 text('BSIT-4A, 1st Semester, S.Y. 2026–2027',.82,4.88,6.00,.32,12,'B0C2D0'),
 text('Redjan Phil S. Visitacion, Kurt Collin Clint Mabalod\nLollaine Guill J. Puerte, Von Jushua Peje',.82,5.55,6.25,.65,11,'B0C2D0'),
 text('December 4, 2026',.82,6.50,3,.26,10,'B0C2D0')
 ],'') )
S('ELECOM connects election management and student voting','PROJECT OVERVIEW',[
 box('WEB MANAGEMENT PORTAL',.72,1.72,5.25,1.35,16,NAVY,True,'E7EFF5'),text('Administrators manage election activity, candidacy applications, documents, election information, and student support.',.95,2.22,4.82,.75,13,INK),
 box('FLUTTER MOBILE APP',6.90,1.72,5.25,1.35,16,NAVY,True,'F0EBDD'),text('Students view election information, submit candidacy applications, and vote.',7.13,2.22,4.82,.75,13,INK),
 box('DJANGO APPLICATION LAYER',.72,3.45,5.25,1.35,16,NAVY,True,'E4F0F0'),text('Authenticates requests, applies application logic, and connects the web portal and mobile API to PostgreSQL.',.95,3.95,4.82,.75,13,INK),
 box('PIT ASSESSMENT SCOPE',6.90,3.45,5.25,1.35,16,NAVY,True,'E7EFF5'),text('Hosting, service health, database integration, security, monitoring, backups, and maintenance.',7.13,3.95,4.82,.75,13,INK),
 box('Presentation focus: server administration and maintenance, not every app feature',.72,5.40,11.43,.65,14,NAVY,True,SOFT)
])
S('Requests pass through Nginx and Gunicorn to PostgreSQL','DEPLOYMENT ARCHITECTURE',[
 box('CLIENT',.72,2.00,2.25,1.40,15,NAVY,True,'E7EFF5'),text('Browser or\nFlutter app',.95,2.52,1.80,.68,13,INK),
 box('NGINX',3.18,2.00,2.25,1.40,15,NAVY,True,'E4F0F0'),text('HTTPS, static files,\nreverse proxy',3.41,2.52,1.80,.68,13,INK),
 box('GUNICORN',5.64,2.00,2.25,1.40,15,NAVY,True,'E4F0F0'),text('Django on\n127.0.0.1:8000',5.87,2.52,1.80,.68,13,INK),
 box('POSTGRESQL',8.10,2.00,2.25,1.40,15,NAVY,True,'F0EBDD'),text('Election and\napplication data',8.33,2.52,1.80,.68,13,INK),
 text('HTTPS request',2.86,2.42,.35,.25,10,TEAL,True),text('forward',5.30,2.42,.35,.25,10,TEAL,True),text('read / update',7.75,2.42,.35,.25,10,TEAL,True),
 box('SEPARATE ADMINISTRATION PATH',.72,4.10,11.43,1.32,14,NAVY,True,'E7EFF5'),text('CloudBeaver runs in Docker and is reverse-proxied by Nginx at elecom-db.duckdns.org. Access uses Nginx Basic Authentication and a separate CloudBeaver login. The administration tool is separate from normal app requests.',.98,4.60,10.95,.62,13,INK)
])
S('Earlier recovery confirmed web access; repeat the checks now','WEB SERVER AND APPLICATION',[
 box('OBSERVED EARLIER',.72,1.65,5.30,1.55,14,TEAL,True,'E4F0F0'),text('The HTTPS login page and administrator dashboard loaded during recovery. This confirms web and backend communication at that time.',.98,2.15,4.78,.85,13,INK),
 box('CONFIGURED DELIVERY',6.80,1.65,5.35,1.55,14,TEAL,True,'E7EFF5'),text('Nginx handles HTTPS and static files, then forwards backend requests to Gunicorn. Gunicorn runs Django as the elecom service account.',7.06,2.15,4.82,.85,13,INK),
 box('SERVICE CONFIGURATION',.72,3.55,5.30,1.25,14,AMBER,True,'F0EBDD'),text('One worker, two threads, localhost binding, and systemd restart after failure.',.98,4.05,4.78,.60,13,INK),
 box('CAPTURE CURRENT EVIDENCE',6.80,3.55,5.35,1.25,14,AMBER,True,'F0EBDD'),text('Open the deployed URL. Show current Nginx and Gunicorn status with the time of the check.',7.06,4.05,4.82,.60,13,INK),
 box('CURRENT STATUS: availability and service state need a fresh check before submission',.72,5.35,11.43,.62,13,RED,True,'FCEFDA')
])
S('Database access worked during recovery, but active settings need confirmation','DATABASE INTEGRATION',[
 box('DATABASE PLATFORM',.72,1.62,3.55,1.35,14,TEAL,True,'E4F0F0'),text('PostgreSQL 16. Intended database: elecom_db. Dedicated account: elecom_user.',.96,2.10,3.07,.72,12.5,INK),
 box('PRIOR OBSERVATION',4.88,1.62,3.55,1.35,14,AMBER,True,'F0EBDD'),text('Dashboard showed restored records. CloudBeaver displayed database tables during recovery.',5.12,2.10,3.07,.72,12.5,INK),
 box('OPEN CONFIGURATION QUESTION',8.95,1.62,3.20,1.35,13,RED,True,'FCEFDA'),text('Earlier inspection found a mismatch in intended and active Django database settings.',9.19,2.10,2.72,.72,12,INK),
 box('SAFE DEMONSTRATION',.72,3.45,5.30,1.40,14,NAVY,True,'E7EFF5'),text('Show a read-only data-dependent view or a non-production test operation. Explain how Django reads or updates PostgreSQL.',.98,3.95,4.78,.75,13,INK),
 box('PROTECT LIVE DATA',6.80,3.45,5.35,1.40,14,NAVY,True,'E7EFF5'),text('Confirm effective database name, user, and host without exposing secrets. Do not modify live election data for the demo.',7.06,3.95,4.82,.75,13,INK),
 box('Passwords and private configuration must stay off-screen',.72,5.35,11.43,.58,13,RED,True,'FCEFDA')
])
S('Several access controls are configured; verify hardening gaps','SECURITY AND ACCESS CONTROL',[
 box('REPORTED AS CONFIGURED',.72,1.58,5.30,.55,14,TEAL,True,'E4F0F0'),
 text('HTTPS certificates for both domains\nDedicated elecom service account\nPrivate Gunicorn and PostgreSQL listeners\nRestricted database login and Docker bridge rule\nPrivate backend .env permissions\nTwo CloudBeaver logins; anonymous access off',.92,2.32,5.08,2.72,14,INK),
 box('RECOMMENDED CHECKS',6.80,1.58,5.35,.55,14,AMBER,True,'F0EBDD'),
 text('Verify firewall and public port exposure\nReview HTTPS proxy, secure-cookie, and HSTS settings\nConfirm certificate renewal and SSH controls\nReview database privileges and patch status\nSet up protected off-server backups and test restoration\nConfirm rotation of any exposed service credential',7.00,2.32,5.08,2.72,14,INK),
 box('A successful login alone does not prove the deployment is fully hardened',.72,5.50,11.43,.58,13,NAVY,True,SOFT)
])
S('The 1-vCPU, 1-GB host leaves limited headroom for heavy tasks','MONITORING AND TROUBLESHOOTING',[
 box('RESOURCE PROFILE AT SETUP',.72,1.62,4.15,3.64,15,WHITE,True,NAVY),text('1 vCPU     1 GB RAM',.98,2.25,3.62,.60,22,WHITE,True),text('2 GB swap was configured. CloudBeaver received memory limits. Sustained concurrent performance has not been established, especially for face verification or other intensive operations.',.98,3.05,3.62,1.70,13,'DFE9F1'),
 box('HEALTH CHECKS',5.45,1.62,6.70,.55,14,TEAL,True,'E4F0F0'),text('Nginx, Gunicorn, PostgreSQL, and CloudBeaver status\nCPU load, memory, swap, and disk space\nApplication and web server logs\nHTTPS certificate and backup results',5.70,2.32,6.15,1.38,14,INK),
 box('TROUBLESHOOTING EXAMPLE',5.45,4.00,6.70,.55,14,AMBER,True,'F0EBDD'),text('Python 3.10 could not meet the Django requirement. The environment moved to Python 3.12, dependencies installed, and the web app later loaded. Check runtime requirements before changing production.',5.70,4.68,6.15,1.00,12.5,INK)
])
S('Back up the full deployment and test recovery away from production','BACKUP AND RECOVERY',[
 box('DATABASE',.72,1.62,2.68,1.60,14,TEAL,True,'E4F0F0'),text('PostgreSQL dump\nVerify completion\nStore off-server',.95,2.12,2.22,.82,12.5,INK),
 box('APPLICATION',3.62,1.62,2.68,1.60,14,TEAL,True,'E7EFF5'),text('Source and release\nUploads and external assets',3.85,2.12,2.22,.82,12.5,INK),
 box('CONFIGURATION',6.52,1.62,2.68,1.60,14,TEAL,True,'E7EFF5'),text('Private settings\nNginx and Gunicorn files',6.75,2.12,2.22,.82,12.5,INK),
 box('ADMIN TOOL',9.42,1.62,2.73,1.60,14,TEAL,True,'F0EBDD'),text('CloudBeaver workspace\nOptional settings backup',9.65,2.12,2.25,.82,12.5,INK),
 box('RECOVERY PRINCIPLES',.72,3.72,11.43,.52,14,NAVY,True,'E7EFF5'),text('Keep an independently stored copy. Git does not replace database, configuration, or upload backups. Use a non-production file, database, or isolated environment to demonstrate restoration. Never delete production files or alter live records.',.95,4.43,10.95,.88,13,INK),
 box('Earlier database import was observed; scheduled off-server backups and restore tests remain unverified',.72,5.62,11.43,.58,12,RED,True,'FCEFDA')
])
S('Use a recurring maintenance rhythm and record the evidence','PREVENTIVE MAINTENANCE PLAN',[
 box('DAILY',.72,1.50,1.45,.48,12,WHITE,True,NAVY),text('Check availability, failures, disk space, and backup results. Create a database backup and protected off-server copy.',2.42,1.55,9.55,.43,12.5,INK),
 box('WEEKLY',.72,2.30,1.45,.48,12,WHITE,True,NAVY),text('Review logs, resource use, and failed access attempts.',2.42,2.35,9.55,.43,12.5,INK),
 box('MONTHLY',.72,3.10,1.45,.48,12,WHITE,True,NAVY),text('Review accounts, privileges, firewall rules, and updates. Run an isolated restoration test.',2.42,3.15,9.55,.43,12.5,INK),
 box('BEFORE DEPLOY',.72,3.90,1.45,.48,10.5,WHITE,True,NAVY),text('Create a backup; review code changes, dependencies, and migrations.',2.42,3.95,9.55,.43,12.5,INK),
 box('AFTER DEPLOY',.72,4.70,1.45,.48,10.5,WHITE,True,NAVY),text('Verify user access, services, database operations, and static files.',2.42,4.75,9.55,.43,12.5,INK),
 box('This is a proposed schedule until the team implements it and records evidence',.72,5.70,11.43,.55,12.5,RED,True,'FCEFDA')
])
S('Demonstrate the four scored areas with current, safe evidence','FINAL PIT DEMONSTRATION',[
 box('01  WEB SERVER',.72,1.62,2.68,2.45,12,TEAL,True,'E4F0F0'),text('Open deployed URL\nShow Nginx and Gunicorn status\nExplain static files and proxy flow',.94,2.20,2.22,1.50,12.5,INK),
 box('02  DATABASE',3.62,1.62,2.68,2.45,12,TEAL,True,'E7EFF5'),text('Name PostgreSQL and database\nShow sanitized active settings\nProve a safe data-dependent operation',3.84,2.20,2.22,1.50,12.5,INK),
 box('03  INTEGRATION',6.52,1.62,2.68,2.45,12,TEAL,True,'E7EFF5'),text('Trace a request to Django\nExplain the PostgreSQL read or update\nShow a data-backed app view',6.74,2.20,2.22,1.50,12.5,INK),
 box('04  DOCUMENTATION',9.42,1.62,2.73,2.45,11,TEAL,True,'F0EBDD'),text('Show security controls\nPresent monitoring and recovery plan\nIdentify items awaiting evidence',9.64,2.20,2.25,1.50,12.5,INK),
 box('BEFORE PRESENTING',.72,4.45,11.43,.50,14,NAVY,True,'E7EFF5'),text('Refresh service and HTTPS checks. Resolve the active database host/user discrepancy. Capture monitoring readings. Prepare a sanitized screen view and an isolated recovery example if available. Ensure every member can explain their part.',.96,5.10,10.95,.78,12.5,INK)
])

# XML helpers
NSP='http://schemas.openxmlformats.org/presentationml/2006/main'; NSA='http://schemas.openxmlformats.org/drawingml/2006/main'; NSR='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
def esc(t): return html.escape(t,quote=False)
def shape_xml(item,sid):
 t,x,y,w,h,sz,color,bold,fill,kind=item
 offx,offy,cx,cy=[int(v*EMU) for v in (x,y,w,h)]
 shape_name='Shape '+str(sid)
 geom='roundRect' if kind=='box' else 'rect'
 fillxml=f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>' if fill else '<a:noFill/>'
 linexml='<a:ln><a:noFill/></a:ln>'
 runs=[]
 for ln in t.split('\n'):
  runs.append(f'<a:p><a:pPr algn="l"/><a:r><a:rPr lang="en-US" sz="{int(sz*100)}" b="{1 if bold else 0}"><a:solidFill><a:srgbClr val="{color}"/></a:solidFill><a:latin typeface="Aptos"/></a:rPr><a:t>{esc(ln)}</a:t></a:r><a:endParaRPr lang="en-US" sz="{int(sz*100)}"/></a:p>')
 return f'<p:sp><p:nvSpPr><p:cNvPr id="{sid}" name="{shape_name}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="{offx}" y="{offy}"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="{geom}"><a:avLst/></a:prstGeom>{fillxml}{linexml}</p:spPr><p:txBody><a:bodyPr wrap="square" anchor="ctr" lIns="140000" rIns="140000" tIns="90000" bIns="70000"><a:normAutofit/></a:bodyPr><a:lstStyle/>{"".join(runs)}</p:txBody></p:sp>'

def make_slide(i,data):
 title,section,items,source=data
 bg=DEEP if i==1 else PALE
 shapes=['<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>']
 sid=2
 def add(item):
  nonlocal sid
  shapes.append(shape_xml(item,sid));sid+=1
 if i==1:
  add(box('',0,0,13.333,7.5,12,WHITE,False,DEEP));add(text(section,.82,.52,7.0,.35,12,TEAL,True));
  # editable cover title has manual wraps added by empty title shape is separate below
  add(text('ELECOM server\ndeployment assessment',.82,1.15,6.2,1.55,34,WHITE,True))
  # remove duplicate initial title shape generated from generic branch: overwrite initial title above? we'll keep title line only once by avoid first add
 else:
  add(box('',0,0,13.333,7.5,12,WHITE,False,PALE))
  add(box('',0,0,.10,7.5,12,WHITE,False,TEAL))
  add(text(section,.60,.28,8.6,.25,10,TEAL,True))
  add(text(title,.60,.58,12.05,.58,27,NAVY,True))
  add(box('',.60,1.30,12.05,.015,10,WHITE,False,LINE))
  add(text('ELECOM  |  IT412 SYSTEM ADMINISTRATION AND MAINTENANCE',.60,7.15,9.8,.18,8,MUTED))
  add(text(str(i),12.35,7.12,.4,.2,9,MUTED))
 for it in items: add(it)
 if source: add(text(source,.60,6.88,12.0,.19,8,MUTED))
 return f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:sld xmlns:a="{NSA}" xmlns:r="{NSR}" xmlns:p="{NSP}"><p:cSld><p:bg><p:bgPr><a:solidFill><a:srgbClr val="{bg}"/></a:solidFill><a:effectLst/></p:bgPr></p:bg><p:spTree>{"".join(shapes)}</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>'

content_types=['<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>','<Default Extension="xml" ContentType="application/xml"/>','<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>','<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>','<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>','<Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>']
for i in range(1,len(slides)+1): content_types.append(f'<Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>')
ct=f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">{"".join(content_types)}</Types>'
rootrels='<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/></Relationships>'
presids=''.join(f'<p:sldId id="{255+i}" r:id="rId{i+1}"/>' for i in range(len(slides)))
pres=f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:presentation xmlns:a="{NSA}" xmlns:r="{NSR}" xmlns:p="{NSP}"><p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst><p:sldIdLst>{presids}</p:sldIdLst><p:sldSz cx="{W}" cy="{H}" type="screen16x9"/><p:notesSz cx="6858000" cy="9144000"/><p:defaultTextStyle/></p:presentation>'
presrels=['<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>']
for i in range(len(slides)):presrels.append(f'<Relationship Id="rId{i+2}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i+1}.xml"/>')
rels=lambda arr:f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{"".join(arr)}</Relationships>'
master=f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:sldMaster xmlns:a="{NSA}" xmlns:r="{NSR}" xmlns:p="{NSP}"><p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld><p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/><p:sldLayoutIdLst><p:sldLayoutId id="1" r:id="rId1"/></p:sldLayoutIdLst><p:txStyles><p:titleStyle/><p:bodyStyle/><p:otherStyle/></p:txStyles></p:sldMaster>'
layout=f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:sldLayout xmlns:a="{NSA}" xmlns:r="{NSR}" xmlns:p="{NSP}" type="blank" preserve="1"><p:cSld name="Blank"><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sldLayout>'
theme='<?xml version="1.0" encoding="UTF-8" standalone="yes"?><a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="ELECOM"><a:themeElements><a:clrScheme name="ELECOM"><a:dk1><a:srgbClr val="0B172A"/></a:dk1><a:lt1><a:srgbClr val="FFFFFF"/></a:lt1><a:dk2><a:srgbClr val="243446"/></a:dk2><a:lt2><a:srgbClr val="F4F7FA"/></a:lt2><a:accent1><a:srgbClr val="17A99B"/></a:accent1><a:accent2><a:srgbClr val="F2B13D"/></a:accent2><a:accent3><a:srgbClr val="C00000"/></a:accent3><a:accent4><a:srgbClr val="657486"/></a:accent4><a:accent5><a:srgbClr val="DCE4EA"/></a:accent5><a:accent6><a:srgbClr val="E7EFF5"/></a:accent6><a:hlink><a:srgbClr val="0563C1"/></a:hlink><a:folHlink><a:srgbClr val="954F72"/></a:folHlink></a:clrScheme><a:fontScheme name="Aptos"><a:majorFont><a:latin typeface="Aptos Display"/></a:majorFont><a:minorFont><a:latin typeface="Aptos"/></a:minorFont></a:fontScheme><a:fmtScheme name="Office"><a:fillStyleLst/><a:lnStyleLst/><a:effectStyleLst/><a:bgFillStyleLst/></a:fmtScheme></a:themeElements></a:theme>'
with zipfile.ZipFile(OUT,'w',zipfile.ZIP_DEFLATED) as z:
 z.writestr('[Content_Types].xml',ct);z.writestr('_rels/.rels',rootrels);z.writestr('ppt/presentation.xml',pres);z.writestr('ppt/_rels/presentation.xml.rels',rels(presrels));z.writestr('ppt/slideMasters/slideMaster1.xml',master);z.writestr('ppt/slideMasters/_rels/slideMaster1.xml.rels',rels(['<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>','<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/>']));z.writestr('ppt/slideLayouts/slideLayout1.xml',layout);z.writestr('ppt/slideLayouts/_rels/slideLayout1.xml.rels',rels(['<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/>']));z.writestr('ppt/theme/theme1.xml',theme)
 for i,data in enumerate(slides,1):
  z.writestr(f'ppt/slides/slide{i}.xml',make_slide(i,data));z.writestr(f'ppt/slides/_rels/slide{i}.xml.rels',rels(['<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>']))
print(OUT.resolve(),len(slides),OUT.stat().st_size)


