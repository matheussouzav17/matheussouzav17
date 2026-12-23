"""Textos das imagens. Para mudar o perfil, edite aqui e rode: python profile/build.py"""

PROJECT_STACK = {
    "erp": ["Node.js", "Express", "Supabase", "JWT", "PWA"],
    "cvscout": ["Java", "Spring Boot", "PostgreSQL", "Spring AI"],
    "resumatch": ["Python", "FastAPI", "Claude API", "Tailwind"],
    "erros": ["Python", "Streamlit", "Supabase", "SQLite"],
}

CONTENT = {
    "pt": {
        "role": "Desenvolvedor Full-Stack Júnior",
        "tagline": "Aplicações web, dados e IA para resolver problemas reais de empresas",
        "place": "Aveiro, Portugal · aberto a oportunidades",
        "titles": {"about": "Sobre", "services": "O que eu faço", "projects": "Projetos em destaque",
                   "stack": "Tecnologias", "stats": "Atividade", "contact": "Contacto"},
        "about_label": "sobre mim",
        "about": "Desenvolvedor full-stack júnior em Aveiro. Construo aplicações web completas, da base de "
                 "dados ao ecrã, e já tenho um sistema em uso por um cliente real, o Bordaveiro. Venho da "
                 "logística, por isso gosto de pegar em problemas do dia a dia de uma empresa e "
                 "transformá-los em sistemas simples. Estudo Programação de Sistemas de Informação na "
                 "Universidade de Aveiro.",
        "points_label": "o que trago",
        "points": ["Projeto no ar com cliente real", "Experiência em logística", "Autonomia para pesquisar e testar"],
        "services": [
            ("web", "Aplicações web", "Do ecrã à base de dados, com perfis de acesso e portal do cliente."),
            ("api", "APIs e back-end", "Node.js, FastAPI e Spring Boot, com autenticação JWT e testes."),
            ("data", "Dados e dashboards", "Modelação SQL, painéis de análise e exportação para Excel."),
            ("ai", "IA aplicada", "LLM em tarefas concretas, com verificação do que a IA responde."),
        ],
        "projects": {
            "erp": ("SISTEMA · CLIENTE REAL", "Bordaveiro", "NO AR",
                    "Site e ERP de uma empresa de bordados: pedidos, orçamentos em PDF, stock e clientes, "
                    "com portal do cliente e instalação como app."),
            "cvscout": ("IA · RECRUTAMENTO", "CVScout", "BACK-END V1",
                        "Triagem de currículos para várias empresas: a IA sugere um ranking justificado e "
                        "o recrutador decide. Pensado para o RGPD e o AI Act."),
            "resumatch": ("IA · CARREIRA", "ResuMatch AI", "CÓDIGO",
                          "Adapta currículos e cartas aos filtros ATS de cada vaga, com verificação "
                          "automática para não inventar experiências."),
            "erros": ("DADOS · LOGÍSTICA", "Controlo de Erros", "CÓDIGO",
                      "Regista trocas, faltas e excessos em encomendas e mostra quando e com quem "
                      "acontecem, com mapa de calor por operador e hora."),
        },
        "stats": ["contribuições em 12 meses", "dias com contribuições", "dias seguidos (recorde)", "repositórios públicos"],
        "updated": "só atividade pública · atualizado em {}",
        "langs": "linguagens nos repositórios públicos",
        "heatmap": "contribuições no último ano",
        "heatmap3d": "o mesmo ano em 3D: quanto mais alto, mais contribuições",
        "less": "menos", "more": "mais", "date": "%d/%m/%Y",
        "months": "jan fev mar abr mai jun jul ago set out nov dez".split(),
        "thanks": "Obrigado pela visita",
    },
    "en": {
        "role": "Junior Full-Stack Developer",
        "tagline": "Web apps, data and AI that solve real business problems",
        "place": "Aveiro, Portugal · open to opportunities",
        "titles": {"about": "About", "services": "What I do", "projects": "Featured projects",
                   "stack": "Technologies", "stats": "Activity", "contact": "Contact"},
        "about_label": "about me",
        "about": "Junior full-stack developer in Aveiro. I build complete web applications, from the database "
                 "to the screen, and already have a system in use by a real client, Bordaveiro. I come from "
                 "logistics, so I like taking everyday business problems and turning them into simple "
                 "systems. I study Information Systems Programming at the University of Aveiro.",
        "points_label": "what I bring",
        "points": ["Live project for a real client", "Hands-on logistics experience", "Independent research and testing"],
        "services": [
            ("web", "Web applications", "From screen to database, with access roles and a customer portal."),
            ("api", "APIs and back-end", "Node.js, FastAPI and Spring Boot, with JWT auth and tests."),
            ("data", "Data and dashboards", "SQL modelling, analysis dashboards and Excel export."),
            ("ai", "Applied AI", "LLMs for concrete tasks, with checks on what the AI answers."),
        ],
        "projects": {
            "erp": ("SYSTEM · REAL CLIENT", "Bordaveiro", "LIVE",
                    "Website and ERP for an embroidery company: orders, PDF quotes, stock and customers, "
                    "with a customer portal and an installable app."),
            "cvscout": ("AI · RECRUITMENT", "CVScout", "BACK-END V1",
                        "Multi-company resume screening: the AI suggests a justified ranking and the "
                        "recruiter decides. Designed for GDPR and the AI Act."),
            "resumatch": ("AI · CAREER", "ResuMatch AI", "CODE",
                          "Tailors resumes and cover letters to each job's ATS filters, with an automatic "
                          "check so it never invents experience."),
            "erros": ("DATA · LOGISTICS", "Order Error Tracker", "CODE",
                      "Logs swaps, shortages and surpluses in orders and shows when and with whom they "
                      "happen, with a heatmap by operator and hour."),
        },
        "stats": ["contributions in 12 months", "days with contributions", "longest streak (days)", "public repositories"],
        "updated": "public activity only · updated {}",
        "langs": "languages in public repositories",
        "heatmap": "contributions in the last year",
        "heatmap3d": "the same year in 3D: the taller, the more contributions",
        "less": "less", "more": "more", "date": "%Y-%m-%d",
        "months": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(),
        "thanks": "Thanks for visiting",
    },
}
