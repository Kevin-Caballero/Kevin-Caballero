"""Builds en/index.html from index.html. Run it after every change to index.html.

It fails if a Spanish text has no translation, so both versions stay in step.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).parent
TEXTS = [
    # Head
    ('<html lang="es">', '<html lang="en">'),
    ('Kevin Caballero | Ingeniero de software y CTO de Mercius', 'Kevin Caballero | Software Engineer and CTO at Mercius'),
    ('content="Ingeniero de software. Cofundador y CTO de Mercius. Más de 6 años diseñando microservicios y aplicaciones web y móviles."', 'content="Software engineer. Co-founder and CTO at Mercius. More than 6 years designing microservices and web and mobile applications."'),
    ('<link rel="canonical" href="https://caballerokevin.com/">', '<link rel="canonical" href="https://caballerokevin.com/en/">'),
    ('<meta property="og:url" content="https://caballerokevin.com/">', '<meta property="og:url" content="https://caballerokevin.com/en/">'),
    ('<meta property="og:locale" content="es_ES">\n<meta property="og:locale:alternate" content="en_US">', '<meta property="og:locale" content="en_US">\n<meta property="og:locale:alternate" content="es_ES">'),
    ('Las letras KVN dibujadas con puntos blancos sobre fondo negro', 'The letters KVN drawn with white dots on a black background'),
    ('"@id":"https://caballerokevin.com/#page","url":"https://caballerokevin.com/"', '"@id":"https://caballerokevin.com/en/#page","url":"https://caballerokevin.com/en/"'),
    ('"inLanguage":"es"', '"inLanguage":"en"'),
    ('"jobTitle":"Cofundador y CTO"', '"jobTitle":"Co-founder and CTO"'),
    ('Ingeniero de software con más de 6 años de experiencia en microservicios, web, móvil e integración de IA.', 'Software engineer with more than 6 years of experience in microservices, web, mobile and AI integration.'),
    ('"Microservicios"', '"Microservices"'),
    ('"Inteligencia artificial"', '"Artificial intelligence"'),
    # Page
    ('Volver al inicio', 'Back to start'),
    ('<b>Ingeniero de software. Cofundador y CTO de Mercius.</b>', '<b>Software engineer. Co-founder and CTO at Mercius.</b>'),
    ('Más de 6 años diseñando microservicios y aplicaciones web y móviles, de la arquitectura a producción. Especializado en TypeScript y en integrar inteligencia artificial en productos reales.', 'More than 6 years designing microservices and web and mobile applications, from architecture to production. Specialised in TypeScript and in bringing artificial intelligence into real products.'),
    ('Leer el CV', 'Read my CV'),
    ('Escríbeme', 'Email me'),
    ('<nav id="lang" aria-label="Idioma"><span aria-current="true">ES</span><a href="/en/" hreflang="en" lang="en" aria-label="English">EN</a></nav>', '<nav id="lang" aria-label="Language"><a href="/" hreflang="es" lang="es" aria-label="Español">ES</a><span aria-current="true">EN</span></nav>'),
    ('aria-label="Trayectoria"', 'aria-label="Background"'),
    ('aria-controls="jobs">Experiencia<', 'aria-controls="jobs">Experience<'),
    ('aria-controls="studies">Formación<', 'aria-controls="studies">Education<'),
    ('Figura hecha de puntos', 'Figure made of dots'),
    ('Tu navegador no puede dibujar la figura', 'Your browser cannot draw the figure'),
    # Shared by the panel and the CV
    ('Cofundé Mercius y dirijo la parte técnica: arquitectura, desarrollo y decisiones de producto. Creamos un agente de IA que llama y escribe por WhatsApp a los contactos del CRM, recupera los que se quedaron parados y hace los seguimientos a cualquier hora.', 'I co-founded Mercius and lead the technical side: architecture, development and product decisions. We build an AI agent that calls CRM contacts and messages them on WhatsApp, re-engages the ones that went quiet and handles follow-ups at any hour.'),
    ('Diseñé y desarrollé APIs y microservicios con NestJS para el software que gestiona la operativa diaria de casinos. Llevé funcionalidades de principio a fin, desde la definición con Producto y QA hasta el soporte en producción, con Angular, Ionic y procesos ETL en Python.', 'I designed and built APIs and microservices with NestJS for the software that runs the daily operations of casinos. I took features from start to finish, from definition with Product and QA to production support, using Angular, Ionic and ETL processes in Python.'),
    ('Desarrollé aplicaciones para una empresa del sector ferroviario, con interfaces en Angular y lógica de negocio en Spring Boot. Creé componentes reutilizables, integré APIs, escribí tests y di soporte en producción.', 'I built applications for a company in the railway sector, with Angular interfaces and business logic in Spring Boot. I created reusable components, integrated APIs, wrote tests and provided production support.'),
    ('Desarrollé nuevas funcionalidades de una plataforma de gestión documental, en web y en móvil, con React, React Native y NestJS sobre AWS. Participé en todo el ciclo: análisis, desarrollo, tests, revisión y soporte.', 'I built new features for a document management platform, on web and mobile, with React, React Native and NestJS on AWS. I took part in the whole cycle: analysis, development, testing, review and support.'),
    ('Implanté la integración y el despliegue continuos con GitLab en una plataforma de apuestas deportivas en .NET. Automaticé tareas con PowerShell y unifiqué el proceso de compilación y despliegue para reducir fallos.', 'I set up continuous integration and deployment with GitLab for a .NET sports betting platform. I automated tasks with PowerShell and unified the build and deployment process to reduce failures.'),
    ('Monté, reparé y verifiqué placas electrónicas SMD. En calidad, hice pruebas funcionales, documenté los fallos e identifiqué sus causas para que no se repitieran.', 'I assembled, repaired and tested SMD circuit boards. In quality control, I ran functional tests, documented faults and identified their causes so they would not happen again.'),
    # Panel
    ("'Cofundador y CTO','Cofundador y CTO. Mayo de 2026, actualidad'", "'Co-founder and CTO','Co-founder and CTO. May 2026 to present'"),
    ("'Ingeniero de software','Ingeniero de software. Junio de 2022 a octubre de 2026'", "'Software engineer','Software engineer. June 2022 to October 2026'"),
    ("'Desarrollador','Desarrollador. Octubre de 2021 a junio de 2022'", "'Developer','Developer. October 2021 to June 2022'"),
    ("'Desarrollador','Desarrollador. Enero a octubre de 2021'", "'Developer','Developer. January to October 2021'"),
    ("'Desarrollo y DevOps','Desarrollo y DevOps. Marzo a diciembre de 2020'", "'Developer and DevOps','Developer and DevOps. March to December 2020'"),
    ("'Técnico electrónico','Técnico electrónico. Marzo de 2016 a octubre de 2018'", "'Electronics technician','Electronics technician. March 2016 to October 2018'"),
    ("'el símbolo de Mercius'", "'the Mercius symbol'"),
    ("'unos dados'", "'a pair of dice'"),
    ("'una locomotora'", "'a steam engine'"),
    ("'unos documentos'", "'some documents'"),
    ("'un balón'", "'a football'"),
    ("'un chip'", "'a chip'"),
    ("'un candado'", "'a padlock'"),
    ("'un birrete'", "'a graduation cap'"),
    ("'una web'", "'a web page'"),
    ("'un móvil y una tableta'", "'a phone and a tablet'"),
    ("'un led'", "'an LED'"),
    ("'Ahora','Máster en Ciberseguridad','UOC','UOC. En curso','Máster en Ciberseguridad y Privacidad, especialidad de Sistemas. Lo acompaño con laboratorios prácticos de redes, Nmap y criptografía.'", "'Now','Cybersecurity Master’s','UOC','UOC. In progress','Master’s in Cybersecurity and Privacy, specialising in Systems. I combine it with hands-on labs in networking, Nmap and cryptography.'"),
    ("'Ingeniería Informática','UOC','UOC. 2022 a 2026','Mención de Software. Mi TFG, iDemos, es una app móvil que reúne las leyes que tramita el Congreso, las explica en lenguaje claro con IA y te deja votar y comparar con tus representantes. Cinco microservicios con NestJS y RabbitMQ, y modelos de lenguaje en local con Ollama.'", "'Computer Science','UOC','UOC. 2022 to 2026','Bachelor’s degree, Software track. My final project, iDemos, is a mobile app that gathers the laws going through the Spanish Congress, explains them in plain language with AI and lets you vote and compare with your representatives. Five microservices with NestJS and RabbitMQ, and local language models with Ollama.'"),
    ('Ver iDemos', 'See iDemos'),
    ("'D.A.W.','Birt LH','Birt LH. 2020 a 2021','Grado superior en Desarrollo de Aplicaciones Web. Aprendí a desarrollar aplicaciones web completas: la interfaz en el navegador, la lógica y las API en el servidor, el diseño de interfaces accesibles y el despliegue en producción.'", "'Web Development','Birt LH','Birt LH. 2020 to 2021','Higher vocational diploma in Web Application Development (D.A.W.). I learned to build complete web applications: the interface in the browser, the logic and APIs on the server, accessible interface design and deployment to production.'"),
    ("'D.A.M.','S.E.I.M.','S.E.I.M. 2018 a 2020','Grado superior en Desarrollo de Aplicaciones Multiplataforma. Aprendí las bases del desarrollo de software: programación orientada a objetos, bases de datos, interfaces de escritorio y móviles, y programación de procesos y servicios en red.'", "'Cross-Platform Apps','S.E.I.M.','S.E.I.M. 2018 to 2020','Higher vocational diploma in Cross-Platform Application Development (D.A.M.). I learned the foundations of software development: object-oriented programming, databases, desktop and mobile interfaces, and programming of processes and network services.'"),
    ("'Productos Electrónicos','Don Bosco','Don Bosco. 2014 a 2016','Grado superior en Desarrollo de Productos Electrónicos. Gané el primer premio de Malakabot 2015 con un robot velocista y participé en el premio nacional Don Bosco de 2016. También colaboré en Enabling the Future, la red de voluntarios que imprime prótesis de mano en 3D, y fui ponente en Malakabot sobre estas prótesis.'", "'Electronic Products','Don Bosco','Don Bosco. 2014 to 2016','Higher vocational diploma in Electronic Product Development. I won first prize at Malakabot 2015 with a speed robot and took part in the 2016 Don Bosco national award. I also contributed to Enabling the Future, the volunteer network that 3D-prints prosthetic hands, and gave a talk at Malakabot about these prosthetics.'"),
    ("'Portfolio de Kevin Caballero','Elige un trabajo o unos estudios y los puntos formarán otra figura. También puedes pulsar el dibujo para pasar a la siguiente.','las letras KVN entre barras verticales, lllKVNlll'", "'Kevin Caballero’s portfolio','Pick a job or a course and the dots will form another figure. You can also press the drawing to move on to the next one.','the letters KVN between vertical bars, lllKVNlll'"),
    # Full CV
    ('aria-label="CV completo"', 'aria-label="Full CV"'),
    ('>Cerrar<', '>Close<'),
    ('Ingeniero de software con más de 6 años de experiencia: microservicios, web, móvil e integración de IA. Cofundador y CTO de Mercius.', 'Software engineer with more than 6 years of experience: microservices, web, mobile and AI integration. Co-founder and CTO at Mercius.'),
    ('<h3>Experiencia</h3>', '<h3>Experience</h3>'),
    ('Cofundador y CTO<br>Mayo de 2026, actualidad', 'Co-founder and CTO<br>May 2026 to present'),
    ('Ingeniero de software<br>Junio de 2022 a octubre de 2026', 'Software engineer<br>June 2022 to October 2026'),
    ('Desarrollador de software<br>Octubre de 2021 a junio de 2022', 'Software developer<br>October 2021 to June 2022'),
    ('Desarrollador de software<br>Enero a octubre de 2021', 'Software developer<br>January to October 2021'),
    ('Desarrollador de software y DevOps<br>Marzo a diciembre de 2020', 'Software developer and DevOps<br>March to December 2020'),
    ('Técnico electrónico<br>Marzo de 2016 a octubre de 2018', 'Electronics technician<br>March 2016 to October 2018'),
    ('Tecnologías e idiomas', 'Technologies and languages'),
    ('<dt>Interfaz</dt>', '<dt>Front end</dt>'),
    ('<dt>Servidor</dt><dd>NestJS, Spring Boot, .NET, microservicios, colas de mensajes', '<dt>Back end</dt><dd>NestJS, Spring Boot, .NET, microservices, message queues'),
    ('<dt>Despliegue</dt><dd>Contenedores,', '<dt>Deployment</dt><dd>Containers,'),
    ('<dt>Equipo</dt><dd>XP, Scrum, Kanban, 100 % remoto', '<dt>Teamwork</dt><dd>XP, Scrum, Kanban, fully remote'),
    ('<dt>Idiomas</dt><dd>Español nativo, inglés B2 (preparando C1), euskera B1', '<dt>Languages</dt><dd>Native Spanish, English B2 (preparing for C1), Basque B1'),
    ('<h3>Formación</h3>', '<h3>Education</h3>'),
    ('<dt>Actualidad</dt><dd>Máster en Ciberseguridad y Privacidad (Sistemas), UOC', '<dt>Present</dt><dd>Master’s in Cybersecurity and Privacy (Systems), UOC'),
    ('<dt>2022 a 2026</dt><dd>Ingeniería Informática (Software), UOC', '<dt>2022 to 2026</dt><dd>Bachelor’s degree in Computer Science (Software), UOC'),
    ('<dt>2020 a 2021</dt><dd>Grado superior en Desarrollo de Aplicaciones Web, Birt LH', '<dt>2020 to 2021</dt><dd>Higher vocational diploma in Web Application Development, Birt LH'),
    ('<dt>2018 a 2020</dt><dd>Grado superior en Desarrollo de Aplicaciones Multiplataforma, S.E.I.M.', '<dt>2018 to 2020</dt><dd>Higher vocational diploma in Cross-Platform Application Development, S.E.I.M.'),
    ('<dt>2014 a 2016</dt><dd>Grado superior en Desarrollo de Productos Electrónicos, Don Bosco', '<dt>2014 to 2016</dt><dd>Higher vocational diploma in Electronic Product Development, Don Bosco'),
    ('<h3>Proyecto</h3>', '<h3>Project</h3>'),
    ('Trabajo de fin de grado, 2026', 'Final degree project, 2026'),
    ('App móvil que reúne las leyes que tramita el Congreso, las explica en lenguaje claro con IA y permite votar y comparar con los representantes. Cinco microservicios con NestJS y RabbitMQ, app con React Native y modelos de lenguaje en local con Ollama.', 'Mobile app that gathers the laws going through the Spanish Congress, explains them in plain language with AI and lets people vote and compare with their representatives. Five microservices with NestJS and RabbitMQ, a React Native app and local language models with Ollama.'),
    ('<h3>Reconocimientos</h3>', '<h3>Recognition</h3>'),
    ('Participante en el premio nacional Don Bosco 2016', 'Participant in the 2016 Don Bosco national award'),
    ('Primer puesto en Malakabot 2015, competición de robots velocistas', 'First place at Malakabot 2015, a speed robot competition'),
    ('Participante en el proyecto Enabling the Future y ponente en Malakabot sobre sus prótesis', 'Contributor to Enabling the Future and speaker at Malakabot about its prosthetics'),
]

page = (ROOT / 'index.html').read_text(encoding='utf-8')
missing = [es for es, _ in TEXTS if es not in page]
if missing:
    raise SystemExit('Not found in index.html:\n' + '\n'.join(missing))
for es, en in TEXTS:
    page = page.replace(es, en)

left = re.findall(r'.{0,40}(?:[áéíóúñ¿¡]|\b(?:de|del|con|para|una|los|las|y)\b).{0,40}', re.sub(r'`precision.*?`;?', '', page.replace('Español', ''), flags=re.S))
left = [t for t in left if re.search(r'[áéíóúñ¿¡]|\b(?:del|con|para|una|los|las)\b', t)]
if left:
    raise SystemExit('Still in Spanish:\n' + '\n'.join(left))

(ROOT / 'en').mkdir(exist_ok=True)
(ROOT / 'en' / 'index.html').write_bytes(page.encode('utf-8'))
print('en/index.html written')
