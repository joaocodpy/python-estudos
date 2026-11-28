
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#090d0b">
<title>João | Python Developer</title>

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">

<style>
:root {
    --bg: #090d0b;
    --surface: #101713;
    --surface2: #141e18;
    --border: #202c24;
    --green: #65d69a;
    --text: #edf2ee;
    --muted: #89968d;
    --width: 1100px;
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
}

body {
    background: var(--bg);
    color: var(--text);
    font-family: 'Manrope', sans-serif;
    line-height: 1.7;
}

a {
    text-decoration: none;
    color: inherit;
}

.container {
    width: min(var(--width), calc(100% - 48px));
    margin: auto;
}

/* NAVIGATION */

header {
    height: 82px;
    border-bottom: 1px solid var(--border);
    display: flex;
    align-items: center;
}

.nav {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.logo {
    font-size: 19px;
    font-weight: 800;
    letter-spacing: -1px;
}

.logo span {
    color: var(--green);
}

.nav-links {
    display: flex;
    align-items: center;
    gap: 30px;
}

.nav-links a {
    color: var(--muted);
    font-size: 12px;
    transition: .2s;
}

.nav-links a:hover {
    color: var(--green);
}

.language {
    border: 1px solid var(--border);
    background: var(--surface);
    color: var(--green);
    padding: 8px 13px;
    border-radius: 5px;
    cursor: pointer;
    font-family: 'DM Mono', monospace;
    font-size: 11px;
}

/* HERO */

.hero {
    padding: 120px 0 105px;
    display: grid;
    grid-template-columns: 1.2fr .8fr;
    gap: 70px;
    align-items: center;
}

.eyebrow {
    color: var(--green);
    font: 11px 'DM Mono', monospace;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.hero h1 {
    font-size: clamp(48px, 7vw, 82px);
    line-height: 1.08;
    letter-spacing: -5px;
    margin: 25px 0;
    font-weight: 800;
}

.hero h1 span {
    color: var(--green);
}

.hero-description {
    color: var(--muted);
    max-width: 550px;
    font-size: 15px;
    line-height: 2;
}

.hero-buttons {
    display: flex;
    gap: 13px;
    margin-top: 32px;
    flex-wrap: wrap;
}

.button {
    padding: 12px 20px;
    border: 1px solid var(--border);
    border-radius: 5px;
    font-size: 12px;
    font-weight: 700;
    transition: .25s;
}

.button.primary {
    background: var(--green);
    color: #08120c;
    border-color: var(--green);
}

.button:hover {
    transform: translateY(-3px);
    border-color: var(--green);
}

.code-card {
    background: linear-gradient(145deg, #14241a, #0e1511);
    border: 1px solid #263b2d;
    border-radius: 9px;
    padding: 27px;
    position: relative;
    overflow: hidden;
}

.code-card::before {
    content: "";
    position: absolute;
    width: 220px;
    height: 220px;
    background: var(--green);
    filter: blur(130px);
    opacity: .09;
    right: -90px;
    bottom: -90px;
}

.code-header {
    display: flex;
    justify-content: space-between;
    color: var(--muted);
    font: 11px 'DM Mono', monospace;
    padding-bottom: 20px;
    border-bottom: 1px solid var(--border);
    margin-bottom: 20px;
}

.code-content {
    font: 12px/2.3 'DM Mono', monospace;
    position: relative;
}

.code-key { color: #8bbcff; }
.code-string { color: var(--green); }
.code-function { color: #e7c58b; }
.code-muted { color: #68766d; }

.code-footer {
    margin-top: 25px;
    padding-top: 15px;
    border-top: 1px solid var(--border);
    font-size: 11px;
    color: var(--muted);
}

/* SECTIONS */

section {
    padding: 85px 0;
    border-top: 1px solid var(--border);
}

.section-heading {
    display: flex;
    justify-content: space-between;
    align-items: end;
    margin-bottom: 38px;
    gap: 25px;
}

.section-number {
    font: 11px 'DM Mono', monospace;
    color: var(--green);
    letter-spacing: 2px;
}

.section-heading h2 {
    font-size: 32px;
    letter-spacing: -1.5px;
    margin-top: 8px;
}

.section-description {
    color: var(--muted);
    font-size: 12px;
    max-width: 300px;
}

/* ABOUT */

.about-grid {
    display: grid;
    grid-template-columns: 1.3fr .7fr;
    gap: 20px;
}

.about-text {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 32px;
    color: #aab7ae;
    font-size: 14px;
    line-height: 2.1;
}

.about-facts {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
}

.fact {
    background: var(--surface);
    border: 1px solid var(--border);
    padding: 19px;
    border-radius: 8px;
}

.fact small {
    color: var(--muted);
    display: block;
    font-size: 10px;
    margin-bottom: 7px;
}

.fact strong {
    font-size: 12px;
}

/* SKILLS */

.skills-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 14px;
}

.skill {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 25px;
    transition: .25s;
}

.skill:hover {
    border-color: #477d5c;
    transform: translateY(-4px);
}

.skill-symbol {
    font: 22px 'DM Mono', monospace;
    color: var(--green);
    margin-bottom: 15px;
}

.skill h3 {
    font-size: 13px;
    margin-bottom: 5px;
}

.skill p {
    font-size: 11px;
    color: var(--muted);
}

/* PROJECTS */

.project {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 20px;
    padding: 30px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
    transition: .25s;
}

.project:hover {
    border-color: #477d5c;
    background: var(--surface2);
}

.project-label {
    font: 10px 'DM Mono', monospace;
    color: var(--green);
    letter-spacing: 1px;
}

.project h3 {
    margin: 9px 0;
    font-size: 19px;
}

.project p {
    color: var(--muted);
    font-size: 12px;
    max-width: 600px;
}

.project-arrow {
    color: var(--green);
    font-size: 24px;
}

/* GITHUB */

.github-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 30px;
    text-align: center;
}

.github-card img {
    max-width: 100%;
    height: auto;
    margin: 8px 0;
}

/* CONTACT */

.contact {
    text-align: center;
    padding: 100px 0;
}

.contact h2 {
    font-size: clamp(28px, 5vw, 44px);
    letter-spacing: -2px;
    margin: 15px 0;
}

.contact p {
    color: var(--muted);
    font-size: 13px;
    margin-bottom: 30px;
}

/* FOOTER */

footer {
    border-top: 1px solid var(--border);
    padding: 25px 0;
    color: var(--muted);
    font: 10px 'DM Mono', monospace;
}

.footer-content {
    display: flex;
    justify-content: space-between;
    gap: 15px;
}

/* RESPONSIVE */

@media(max-width: 800px) {
    .hero {
        grid-template-columns: 1fr;
        padding: 85px 0;
        gap: 40px;
    }

    .about-grid {
        grid-template-columns: 1fr;
    }

    .skills-grid {
        grid-template-columns: repeat(2, 1fr);
    }

    .section-heading {
        flex-direction: column;
        align-items: flex-start;
    }
}

@media(max-width: 550px) {
    .container {
        width: calc(100% - 32px);
    }

    header {
        height: auto;
        padding: 20px 0;
    }

    .nav {
        flex-wrap: wrap;
        gap: 20px;
    }

    .nav-links {
        order: 3;
        width: 100%;
        gap: 17px;
        flex-wrap: wrap;
    }

    .hero h1 {
        letter-spacing: -3px;
    }

    .skills-grid {
        grid-template-columns: 1fr 1fr;
    }

    .about-facts {
        grid-template-columns: 1fr 1fr;
    }

    .section-heading h2 {
        font-size: 27px;
    }

    .footer-content {
        flex-direction: column;
    }
}

@media(prefers-reduced-motion: reduce) {
    html { scroll-behavior: auto; }
    *, *::before, *::after {
        transition-duration: .01ms !important;
    }
}
</style>
</head>

<body>

<header>
    <div class="container nav">
        <a href="#" class="logo">JOÃO<span>.</span></a>

        <nav class="nav-links">
            <a href="#about" data-pt="Sobre" data-en="About">Sobre</a>
            <a href="#skills" data-pt="Tecnologias" data-en="Technologies">Tecnologias</a>
            <a href="#projects" data-pt="Projetos" data-en="Projects">Projetos</a>
            <a href="#contact" data-pt="Contato" data-en="Contact">Contato</a>
        </nav>

        <button class="language" id="languageButton" type="button">PT / EN</button>
    </div>
</header>

<main>

<div class="container hero">

    <div>
        <div class="eyebrow"
             data-pt="PORTFÓLIO · DESENVOLVIMENTO PYTHON"
             data-en="PORTFOLIO · PYTHON DEVELOPMENT">
            PORTFÓLIO · DESENVOLVIMENTO PYTHON
        </div>

        <h1>
            <span data-pt="Olá, eu sou" data-en="Hello, I'm">Olá, eu sou</span><br>
            João<span>.</span>
        </h1>

        <p class="hero-description"
           data-pt="Sou um entusiasta da programação, com foco em Python e desenvolvimento de software. Estou construindo minha trajetória na tecnologia por meio de estudos, experimentação e projetos práticos."
           data-en="I'm a programming enthusiast focused on Python and software development. I'm building my path in technology through continuous learning, experimentation and practical projects.">
            Sou um entusiasta da programação, com foco em Python e desenvolvimento de software. Estou construindo minha trajetória na tecnologia por meio de estudos, experimentação e projetos práticos.
        </p>

        <div class="hero-buttons">
            <a class="button primary"
               href="https://github.com/joaocodpy"
               target="_blank"
               rel="noreferrer"
               data-pt="Explorar GitHub ↗"
               data-en="Explore GitHub ↗">
                Explorar GitHub ↗
            </a>

            <a class="button"
               href="#projects"
               data-pt="Ver projetos"
               data-en="View projects">
                Ver projetos
            </a>
        </div>
    </div>

    <div class="code-card">
        <div class="code-header">
            <span>joao.py</span>
            <span>Python</span>
        </div>

        <div class="code-content">
            <span class="code-key">class</span> Developer:<br>
            &nbsp;&nbsp;<span class="code-key">def</span> <span class="code-function">__init__</span>(self):<br>
            &nbsp;&nbsp;&nbsp;&nbsp;self.focus = <span class="code-string">"Python"</span><br>
            &nbsp;&nbsp;&nbsp;&nbsp;self.mindset = <span class="code-string">"Learning"</span><br>
            &nbsp;&nbsp;&nbsp;&nbsp;self.goal = <span class="code-string">"Building"</span><br><br>
            &nbsp;&nbsp;<span class="code-key">def</span> <span class="code-function">keep_learning</span>(self):<br>
            &nbsp;&nbsp;&nbsp;&nbsp;<span class="code-key">return</span> <span class="code-string">"Always improving"</span>
        </div>

        <div class="code-footer"
             data-pt="Em constante evolução."
             data-en="Always improving.">
            Em constante evolução.
        </div>
    </div>

</div>

<section id="about">
    <div class="container">

        <div class="section-heading">
            <div>
                <div class="section-number">01 / PROFILE</div>
                <h2 data-pt="Sobre mim" data-en="About me">Sobre mim</h2>
            </div>

            <p class="section-description"
               data-pt="Conhecimento construído com prática, curiosidade e consistência."
               data-en="Knowledge built through practice, curiosity and consistency.">
                Conhecimento construído com prática, curiosidade e consistência.
            </p>
        </div>

        <div class="about-grid">

            <div class="about-text"
                 data-pt="Atualmente, direciono meus estudos para Python, lógica de programação e fundamentos do desenvolvimento de software. Gosto de entender como as tecnologias funcionam, resolver problemas e transformar ideias em projetos. Meu objetivo é desenvolver uma base técnica sólida e evoluir continuamente como profissional."
                 data-en="I'm currently focusing my studies on Python, programming logic and software development fundamentals. I enjoy understanding how technologies work, solving problems and turning ideas into projects. My goal is to build strong technical foundations and continuously grow as a developer.">
                Atualmente, direciono meus estudos para Python, lógica de programação e fundamentos do desenvolvimento de software. Gosto de entender como as tecnologias funcionam, resolver problemas e transformar ideias em projetos. Meu objetivo é desenvolver uma base técnica sólida e evoluir continuamente como profissional.
            </div>

            <div class="about-facts">

                <div class="fact">
                    <small data-pt="FOCO ATUAL" data-en="CURRENT FOCUS">FOCO ATUAL</small>
                    <strong>Python</strong>
                </div>

                <div class="fact">
                    <small data-pt="ESTUDANDO" data-en="STUDYING">ESTUDANDO</small>
                    <strong data-pt="Lógica de programação" data-en="Programming logic">Lógica de programação</strong>
                </div>

                <div class="fact">
                    <small data-pt="INTERESSE" data-en="INTEREST">INTERESSE</small>
                    <strong data-pt="Desenvolvimento" data-en="Development">Desenvolvimento</strong>
                </div>

                <div class="fact">
                    <small data-pt="OBJETIVO" data-en="GOAL">OBJETIVO</small>
                    <strong data-pt="Crescimento profissional" data-en="Professional growth">Crescimento profissional</strong>
                </div>

            </div>
        </div>
    </div>
</section>

<section id="skills">
    <div class="container">

        <div class="section-heading">
            <div>
                <div class="section-number">02 / TECHNOLOGIES</div>
                <h2 data-pt="Tecnologias e ferramentas" data-en="Technologies & tools">Tecnologias e ferramentas</h2>
            </div>

            <p class="section-description"
               data-pt="Ferramentas presentes na minha rotina de desenvolvimento."
               data-en="Tools that are part of my development workflow.">
                Ferramentas presentes na minha rotina de desenvolvimento.
            </p>
        </div>

        <div class="skills-grid">

            <div class="skill">
                <div class="skill-symbol">Py</div>
                <h3>Python</h3>
                <p data-pt="Linguagem principal" data-en="Main programming language">Linguagem principal</p>
            </div>

            <div class="skill">
                <div class="skill-symbol">VS</div>
                <h3>Visual Studio Code</h3>
                <p data-pt="Ambiente de desenvolvimento" data-en="Development environment">Ambiente de desenvolvimento</p>
            </div>

            <div class="skill">
                <div class="skill-symbol">Git</div>
                <h3>Git</h3>
                <p data-pt="Controle de versão" data-en="Version control">Controle de versão</p>
            </div>

            <div class="skill">
                <div class="skill-symbol">GH</div>
                <h3>GitHub</h3>
                <p data-pt="Repositórios e projetos" data-en="Repositories and projects">Repositórios e projetos</p>
            </div>

        </div>
    </div>
</section>

<section id="projects">
    <div class="container">

        <div class="section-heading">
            <div>
                <div class="section-number">03 / SELECTED WORK</div>
                <h2 data-pt="Projetos em destaque" data-en="Featured projects">Projetos em destaque</h2>
            </div>

            <p class="section-description"
               data-pt="Projetos e estudos que representam minha evolução."
               data-en="Projects and studies that represent my progress.">
                Projetos e estudos que representam minha evolução.
            </p>
        </div>

        <a class="project"
           href="https://github.com/joaocodpy/python-estudos"
           target="_blank"
           rel="noreferrer">

            <div>
                <div class="project-label">PYTHON / LEARNING</div>
                <h3>Python Studies</h3>

                <p data-pt="Repositório dedicado aos meus estudos de Python, exercícios práticos e experimentos com a linguagem."
                   data-en="A repository dedicated to my Python studies, practical exercises and experiments with the language.">
                    Repositório dedicado aos meus estudos de Python, exercícios práticos e experimentos com a linguagem.
                </p>
            </div>

            <div class="project-arrow">↗</div>
        </a>

    </div>
</section>

<section>
    <div class="container">

        <div class="section-heading">
            <div>
                <div class="section-number">04 / ACTIVITY</div>
                <h2 data-pt="Atividade no GitHub" data-en="GitHub activity">Atividade no GitHub</h2>
            </div>
        </div>

        <div class="github-card">
            <img
                src="https://github-readme-stats.vercel.app/api?username=joaocodpy&show_icons=true&hide_border=true&bg_color=101713&title_color=65d69a&icon_color=65d69a&text_color=edf2ee"
                alt="GitHub statistics">

            <br>

            <img
                src="https://github-readme-stats.vercel.app/api/top-langs/?username=joaocodpy&layout=compact&hide_border=true&bg_color=101713&title_color=65d69a&text_color=edf2ee"
                alt="Most used programming languages">
        </div>

    </div>
</section>

<section id="contact" class="contact">
    <div class="container">

        <div class="section-number">05 / CONTACT</div>

        <h2 data-pt="Vamos construir algo interessante." data-en="Let's build something meaningful.">
            Vamos construir algo interessante.
        </h2>

        <p data-pt="Conheça meus projetos e acompanhe minha evolução na programação."
           data-en="Explore my projects and follow my journey in programming.">
            Conheça meus projetos e acompanhe minha evolução na programação.
        </p>

        <a href="https://github.com/joaocodpy"
           target="_blank"
           rel="noreferrer"
           class="button primary">
            GitHub ↗
        </a>

    </div>
</section>

</main>

<footer>
    <div class="container footer-content">
        <span>JOÃO · PYTHON DEVELOPMENT</span>
        <span>© <span id="year"></span> — <span data-pt="Todos os direitos reservados." data-en="All rights reserved.">Todos os direitos reservados.</span></span>
    </div>
</footer>

<script>
const languageButton = document.getElementById("languageButton");

let currentLanguage = "pt";

function changeLanguage() {
    currentLanguage = currentLanguage === "pt" ? "en" : "pt";

    document.documentElement.lang =
        currentLanguage === "pt" ? "pt-BR" : "en";

    document.querySelectorAll("[data-pt]").forEach(element => {
        element.textContent =
            element.getAttribute(`data-${currentLanguage}`);
    });

    languageButton.textContent =
        currentLanguage === "pt" ? "PT / EN" : "EN / PT";
}

languageButton.addEventListener("click", changeLanguage);

document.getElementById("year").textContent =
    new Date().getFullYear();
</script>

</body>
</html>
