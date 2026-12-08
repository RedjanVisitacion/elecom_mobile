from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

OUT=Path('G:/elecom_mobile/outputs/ELECOM_IT412_Final_PIT_Report_Updated.docx')
OUT.parent.mkdir(exist_ok=True)
d=Document()
s=d.sections[0]
s.page_width=Inches(8.5); s.page_height=Inches(11)
s.top_margin=s.bottom_margin=s.left_margin=s.right_margin=Inches(1)
for name in ['Normal','Title','Subtitle','Heading 1','Heading 2','List Bullet','List Number','Header','Footer']:
 st=d.styles[name]; st.font.name='Times New Roman'; st.font.color.rgb=RGBColor(0,0,0)
 st.font.size=Pt(12)
 st.paragraph_format.space_after=Pt(6)
 st.paragraph_format.line_spacing=1.1
for name,size in [('Title',18),('Heading 1',15),('Heading 2',12)]:
 d.styles[name].font.size=Pt(size)
 d.styles[name].font.bold=True
for name in ['Heading 1','Heading 2']:
 d.styles[name].paragraph_format.space_before=Pt(12)
 d.styles[name].paragraph_format.keep_with_next=True
for b in d.styles['Title'].element.xpath('./w:pPr/w:pBdr/w:bottom'): b.set(qn('w:val'),'nil')
s.different_first_page_header_footer=True
p=s.footer.paragraphs[0]; p.alignment=1
p.add_run('ELECOM – IT412 Final PIT   |   ').font.size=Pt(10)
f=OxmlElement('w:fldSimple'); f.set(qn('w:instr'),'PAGE'); p._p.append(f)

def p(t,style=None): return d.add_paragraph(t,style)
def h(t): d.add_heading(t,1)
def sub(t): d.add_heading(t,2)
def table(headers,rows,widths=None):
 t=d.add_table(rows=1, cols=len(headers)); t.autofit=False
 t.style='Table Grid'
 for i,x in enumerate(headers): t.rows[0].cells[i].text=x
 rep=OxmlElement('w:tblHeader'); t.rows[0]._tr.get_or_add_trPr().append(rep)
 for row in rows:
  cells=t.add_row().cells
  for c,v in zip(cells,row): c.text=v
 for ri,row in enumerate(t.rows):
  for ci,c in enumerate(row.cells):
   if widths: c.width=Inches(widths[ci])
   pr=c._tc.get_or_add_tcPr()
   shade=OxmlElement('w:shd'); shade.set(qn('w:fill'),'E7E6E6' if ri==0 else 'FFFFFF'); pr.append(shade)
   for para in c.paragraphs:
    para.paragraph_format.space_after=Pt(4)
    para.paragraph_format.line_spacing=1
    for r in para.runs: r.font.size=Pt(11); r.bold=ri==0
  no=OxmlElement('w:cantSplit'); row._tr.get_or_add_trPr().append(no)
 return t
def page(): d.add_page_break()

p('ELECOM', 'Title').alignment=1
p('Server Deployment Assessment\nand Maintenance Report','Title').alignment=1
p('Final Performance Integration Task','Subtitle').alignment=1
p('IT412 – System Administration and Maintenance').alignment=1
p('1st Semester, S.Y. 2026–2027').alignment=1
p('')
table(['Project information','Details'],[
 ('Approved capstone title','MODERNIZING CAMPUS ELECTIONS: THE USTP OROQUIETA ELECTORAL COMMISSION VOTING SYSTEM'),
 ('Group members','REDJAN PHIL S. VISITACION\nKURT COLLIN CLINT MABALOD\nLOLLAINE GUILL J. PUERTE\nVON JUSHUA PEJE'),('Section','[Insert section]'),
 ('Submission date','[Insert submission date]')],[2,4.5])
p('')
p('Report status','Heading 2')
p('This report describes the established ELECOM deployment and earlier observed setup results. Bracketed fields require group information or current verification evidence. Proposed maintenance and recovery procedures must not be presented as completed tests until supporting evidence is available.')

page(); h('1. Capstone Project Information')
p('ELECOM is an election management system consisting of a web management portal and a Flutter mobile application. Administrators use the web portal to manage election activities, review candidacy applications and supporting documents, monitor election information, and provide student support. Students use the mobile application to access election information, submit candidacy applications, and vote.')
p('The Django backend connects to PostgreSQL and serves both the web portal and mobile application. This report assesses the existing server environment, application accessibility, database integration, security, monitoring, and recovery procedures.')
h('2. Existing Server Environment and Architecture')
table(['Component','Established configuration'],[
 ('Hosting platform','Kamatera cloud server, labelled elecom-servers'),
 ('Operating system','Ubuntu 22.04.5 at setup; current version to be verified'),
 ('Server resources','1 virtual CPU, 1 GB RAM, 20 GB NVMe at setup; 2 GB swap configured'),
 ('Web and application servers','Nginx reverse proxy; Gunicorn managed by systemd'),
 ('Technology stack','Python 3.12, Django, HTML, CSS, JavaScript, Bootstrap; Flutter/Dart mobile app'),
 ('Database','PostgreSQL 16; CloudBeaver administration interface in Docker'),
 ('Application URL','https://el3com.duckdns.org'),
 ('Database administration URL','https://elecom-db.duckdns.org'),
 ('HTTPS','Let’s Encrypt certificates configured through Certbot'),
 ('Deployment paths','Repository: /var/www/elecom\nBackend: /var/www/elecom/backend\nVirtual environment: /var/www/elecom/venv\nStatic files: /var/www/elecom_static')],[1.9,4.6])

page(); sub('Application–server–database architecture')
table(['Stage','Request flow'],[
 ('1. Client','A web browser or Flutter mobile application sends an HTTPS request.'),
 ('2. Web server','Nginx handles HTTPS, serves collected static files, and forwards application requests to Gunicorn at 127.0.0.1:8000.'),
 ('3. Application','Gunicorn runs Django, which authenticates the request and performs application processing.'),
 ('4. Database','Django retrieves or updates PostgreSQL records and returns the response through Nginx.')],[1.3,5.2])
p('CloudBeaver uses a separate HTTPS domain. Nginx forwards its requests to the locally published Docker container port. Database administration requires authentication. CloudBeaver is an administration tool and is separate from the normal application request path.')
h('3. Web Server and Application Verification')
p('Nginx is the public web server. Gunicorn runs the Django application using core.wsgi:application and listens on localhost at port 8000. The configured gunicorn systemd service runs under the dedicated elecom account, uses one worker and two threads, and restarts after a failure.')
p('Nginx serves static resources from /var/www/elecom_static. Requests that require backend processing are forwarded to Gunicorn. The Flutter application uses the same HTTPS backend for its mobile API requests.')
sub('Accessibility and verification evidence')
p('During the earlier recovery session, the HTTPS login page and administrator dashboard loaded successfully. This demonstrated web and application communication at that time. Current availability must be checked before submission.')
for x in ['Open https://el3com.duckdns.org and capture the HTTPS login page.', 'Authenticate and capture the administrator dashboard without student details.', 'Record current Nginx and Gunicorn service status.', 'Record a successful Nginx configuration test.']: p(x,'List Number')
p('Current result and testing date: [Insert actual observations.]')

page(); h('4. Database Server and Integration Verification')
p('ELECOM uses PostgreSQL 16. The intended database is elecom_db, with a dedicated application login named elecom_user. Database settings are supplied through private server configuration; passwords and other secrets must be excluded from the report.')
p('The effective Django database username and host require confirmation because an earlier inspection showed a difference between the intended environment values and active settings. Report the effective nonsecret configuration after verification.')
sub('Application integration')
p('Django communicates with PostgreSQL to retrieve and update election records, candidacy applications, review information, and election settings. During recovery, the administrator dashboard displayed restored records and CloudBeaver displayed database tables. These observations support that database access worked during that session.')
sub('Safe database demonstration')
for x in ['Verify an authenticated database connection and display only the current database and database username.', 'Open the administrator election list and retrieve an existing election record.', 'Capture sanitized connectivity output and the application record view.', 'Record whether both checks succeeded and the date of testing.']: p(x,'List Number')
p('Current database result: [Insert verified database, effective application user, operation demonstrated, and test date.]')
h('5. Security and Access Control Assessment')
table(['Implemented measure','Purpose and verification limit'],[
 ('HTTPS','Certificates were configured for both domains; verify current validity and renewal.'),
 ('Dedicated service account','Gunicorn runs under elecom rather than requiring root privileges.'),
 ('Private listeners','Gunicorn binds to localhost. PostgreSQL was configured for localhost and a private Docker bridge address.'),
 ('Database authentication','A dedicated login and restricted CloudBeaver host authentication rule were configured.'),
 ('Protected configuration','The backend .env was configured with restrictive permissions and ownership.'),
 ('CloudBeaver access controls','Nginx Basic Authentication and a separate application login were configured; anonymous access was disabled during setup.')],[1.9,4.6])

page(); sub('Recommended security improvements')
p('Verify the host firewall and confirm that PostgreSQL and CloudBeaver cannot be reached directly through public ports. Review Django secure-cookie, HTTPS proxy, and HSTS settings. Confirm certificate renewal, review SSH access and database privileges, and establish tested off-server backups. Confirm rotation of any previously exposed private service-account credential.')
p('These are recommendations and outstanding checks. Their completion requires evidence; successful login alone does not establish that the deployment is fully hardened.')
h('6. Server Monitoring and Troubleshooting')
p('Monitor Nginx, Gunicorn, PostgreSQL, and the CloudBeaver container, together with CPU load, memory, swap, disk space, logs, HTTPS certificates, and backup results.')
sub('Identified maintenance concern')
p('The configured server has one virtual CPU and 1 GB RAM shared by the application, database, web server, and CloudBeaver. Face verification and other intensive operations may increase resource pressure. A 2 GB swap file and CloudBeaver memory limits were configured, but sustained concurrent performance has not been established.')
sub('Troubleshooting procedure')
for x in ['Check Nginx, Gunicorn, and PostgreSQL service status.', 'Inspect CPU load, memory, swap, and available disk space.', 'Review recent application and web server logs and CloudBeaver resource use.', 'Identify the cause before changing configuration or restarting services.', 'Apply a targeted correction, repeat the failed request, and document the result.']: p(x,'List Number')
sub('Previous troubleshooting example')
p('The initial Python 3.10 environment could not satisfy the project’s Django requirement. Python 3.12 was installed and a separate application virtual environment was created. Dependency installation completed, the dependency consistency check reported no broken requirements, and the web application subsequently loaded. This demonstrated the need to inspect runtime requirements before selecting the environment.')
p('Current monitoring findings: [Insert service status, resource measurements, relevant log findings, and the verification date.]')

page(); h('7. Backup, Restoration, and Maintenance Plan')
table(['Backup item','Reason'],[
 ('PostgreSQL database','Contains live application and election records.'),
 ('Source and deployment version','Supports consistent application recovery.'),
 ('Private configuration','Preserves deployment settings and integration configuration; store securely.'),
 ('Uploads and external assets','May not be recoverable from Git or the database alone.'),
 ('Nginx and Gunicorn configuration','Restores request routing and application service settings.'),
 ('CloudBeaver workspace, if required','Preserves administration settings; does not replace a database backup.')],[2.1,4.4])
sub('Backup procedure and current status')
p('Create a PostgreSQL backup with pg_dump, check successful completion, and store it in a restricted location. Maintain a protected copy outside the production server. Back up private configuration and deployment files separately. Git source history does not replace database, configuration, or uploaded-file backups.')
p('A database import was observed during earlier recovery. A current scheduled and independently stored backup process has not yet been verified.')
sub('Safe recovery verification')
p('Restore a backup into a separate test database or isolated environment. Confirm expected tables and selected records, and record the result. Do not delete production files, alter live records, or interrupt the application to demonstrate recovery.')
p('Recovery result: [Insert backup date, isolated destination, checks performed, and actual result.]')
sub('Proposed preventive maintenance schedule')
table(['Frequency','Activity'],[
 ('Daily','Check availability, failures, disk space, and backup results; create a database backup and protected off-server copy.'),
 ('Weekly','Review logs, resource usage, and failed access attempts.'),
 ('Monthly','Review accounts, privileges, firewall rules, and updates; perform an isolated restoration test.'),
 ('Before deployment','Create a backup and review changes, dependencies, and migrations.'),
 ('After deployment','Verify access, services, database operations, and static files.')],[1.4,5.1])
p('This schedule is proposed until implementation and supporting evidence are recorded.')

page(); h('8. Supporting Screenshots and Test Results')
p('Add dated evidence below or in an appendix. Each caption should identify what was tested, the observed result, and any limitation. Redact passwords, tokens, private keys, environment-file contents, and identifiable student information.')
table(['Evidence','Required demonstration'],[
 ('A. Hosting and operating system','Cloud server specifications and current OS version.'),
 ('B. Application access','HTTPS login and authenticated administrator dashboard.'),
 ('C. Web services','Current Nginx and Gunicorn status; successful Nginx configuration test.'),
 ('D. Database connectivity','PostgreSQL status and sanitized authenticated connection result.'),
 ('E. Application integration','An existing database record retrieved through the application.'),
 ('F. Security','Sanitized access controls, certificate information, and network restrictions.'),
 ('G. Monitoring','Resource measurements and relevant log findings.'),
 ('H. Backup','Successful backup creation output and backup date.'),
 ('I. Recovery','Isolated restoration destination and verified tables or records.')],[2,4.5])
sub('Evidence record template')
table(['Field','Entry'],[
 ('Evidence reference','[A–I or screenshot number]'),('Test date','[Insert date and time]'),
 ('Test performed','[Describe the check]'),('Observed result','[Record the actual result]'),
 ('Screenshot or output','[Insert sanitized evidence]'),('Limitation or follow-up','[Record any unresolved issue]')],[2,4.5])
p('Assignment reference: IT412 Final Performance Integration Task, “Server Deployment Project Using an Existing Capstone Application,” Weeks 16–17, November 23–December 7, 2026. Deployment details in this draft are based on established project configuration and earlier setup observations; new tests were not performed to prepare this document.')
p('Project title and group-member names follow the title page of FINAL_PENTACODE-Chapter-1_to_Chapter-5, November 2026, supplied by the group.')
d.core_properties.title='ELECOM Server Deployment Assessment and Maintenance Report'
d.core_properties.subject='IT412 Final Performance Integration Task'
d.save(OUT)
print(OUT)
