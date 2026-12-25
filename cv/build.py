"""Builds the CV page. The email comes from the CV_EMAIL variable, so it stays out of the code."""
import os

EMAIL = os.environ["CV_EMAIL"]
t=lambda e,p:f'<span lang="en">{e}</span><span lang="pt">{p}</span>'
def job(title,where,when,items): return f'<h3>{title}</h3><p class="w">{where}, {when}</p><ul>'+''.join(f'<li>{t(*i)}</li>' for i in items)+'</ul>'
def pr(name,tech,desc): return f'<li><b>{name}</b>. {desc} <span class="w">{tech}</span></li>'
body=f'''<h1>Pedro Oliveira</h1>
<p class="role">{t("Quality control, interested in cloud and AI agents","Controlo de qualidade, com interesse em cloud e agentes de IA")}</p>
<p class="w">Aveiro, Portugal | <a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="https://www.linkedin.com/in/encryptedpedro/">linkedin.com/in/encryptedpedro</a> | <a href="https://github.com/EncryptedPedro">github.com/EncryptedPedro</a> | <a href="https://encryptedpedro.pages.dev">encryptedpedro.pages.dev</a></p>
<p class="sum">{t("Over ten years in live sports data, from first-line support to quality control in a 24/7 operation. I'm studying for <span class=nw>AZ-900</span>, with the goal of reaching an AgentOps role.","Mais de dez anos em dados desportivos em direto, da primeira linha de suporte ao controlo de qualidade numa operação 24/7. Estou a estudar para o AZ-900, com o objetivo de trabalhar em AgentOps.")}</p>
<h2>{t("Experience","Experiência")}</h2>
{job("Quality Control Administrator","Stats Perform (Runningball), Aveiro",t("Nov 2020 to present","Nov 2020 até hoje"),[
("Monitor live data in a 24/7 operation, open investigations, log incidents and handle escalations.","Monitorizo dados em direto numa operação 24/7, investigo e registo incidentes e trato de escalations."),
("Communicate with clients in English and follow standard procedures (ISO 9001:2015).","Comunico com clientes em inglês e sigo procedimentos normalizados (ISO 9001:2015)."),
("Trained new colleagues and wrote template responses for them to use.","Dei formação a novos colegas e criei respostas-modelo para eles usarem."),
("Made a small browser extension in HTML, CSS and JavaScript that supports the team of 15 in their daily tasks by spotting common patterns and reducing human error.","Fiz uma pequena extensão de browser em HTML, CSS e JavaScript, que apoia a equipa de 15 pessoas nas tarefas diárias, detetando padrões comuns e reduzindo o erro humano."),
("Updated and maintained an existing extension used to insert error lines automatically.","Atualizei e mantive uma extensão já existente, usada para inserir linhas de erro automaticamente.")])}
{job("Supporter / Scout Multi-sports","Stats Perform (Runningball), Aveiro",t("Mar 2016 to Nov 2020","Mar 2016 a Nov 2020"),[
("Covered and monitored sports data in real time, as first-line support for scouts.","Acompanhei dados desportivos em tempo real, como primeira linha de suporte aos scouts."),
("Checked data against TV pictures and other live sources, and corrected it during the game.","Confirmei dados com imagens de TV e outras fontes em direto, e corrigi-os durante o jogo."),
("Identified multiple software bugs and proposed new features and interface improvements.","Identifiquei vários bugs de software e propus novas funcionalidades e melhorias de interface."),
("Contributed to the ice hockey manual and corrected errors in training material.","Contribuí para o manual de hóquei no gelo e corrigi erros no material de formação.")])}
<h2>{t("Projects","Projetos")}</h2>
<ul>
{pr("Home lab","Docker, AdGuard Home, Tailscale",t("Mini PC running services in Docker, with DNS filtering for the whole network that also works away from home by VPN.","Mini PC com serviços em Docker e filtragem de DNS para toda a rede, que também funciona fora de casa por VPN."))}
{pr(t("AI agents and LLM fine-tuning","Agentes de IA e fine-tuning de LLMs"),"Python",t("Course labs on tool use, memory and routing between agents.","Laboratórios de curso sobre uso de ferramentas, memória e encaminhamento entre agentes."))}
{pr("Create Quest","JavaScript",t("Browser game to gamify monotonous processes, built with Claude.","Jogo para gamification de processos monótonos, feito com o Claude."))}
{pr(t("Emotion detector","Detetor de emoções"),"Python, Flask, Watson NLP",t("Web app that identifies the emotion in a sentence, with unit tests.","App web que identifica a emoção de uma frase, com testes unitários."))}
</ul>
<h2>{t("Certifications","Certificações")}</h2>
<ul>
<li><b>Microsoft Azure Fundamentals (AZ-900)</b>, {t("in progress. Next: AZ-104, Terraform Associate, AZ-401","em curso. A seguir: AZ-104, Terraform Associate, AZ-401")}</li>
<li><b><a href="https://www.coursera.org/account/accomplishments/specialization/JHXTZ08NWKLL">IBM Generative AI Engineering</a></b>, {t("Aug 2026. Python, RAG, LangChain, AI agents, fine-tuning","Ago 2026. Python, RAG, LangChain, agentes de IA, fine-tuning")}</li>
<li><b><a href="https://coursera.org/verify/professional-cert/ATQJ0UL8ND5W">Meta Front-End Developer</a></b>, {t("Feb 2025. JavaScript, React, version control, automated testing","Fev 2025. JavaScript, React, controlo de versões, testes automáticos")}</li>
</ul>
<h2>{t("Education","Formação")}</h2>
<ul>
<li><b>{t("Mathematics, bachelor's degree (not completed)","Licenciatura em Matemática (não concluída)")}</b>, {t("University of Aveiro, 2013 to 2015","Universidade de Aveiro, 2013 a 2015")}</li>
<li><b>{t("Management IT Technician, Level 4","Técnico de Informática de Gestão, nível 4")}</b>, Escola Secundária Jaime Magalhães Lima, {t("2009 to 2012","2009 a 2012")}</li>
</ul>
<h2>{t("Skills","Competências")}</h2>
<p><b>{t("Operations","Operações")}:</b> {t("data quality control, live monitoring, incident logging, escalation, first-line support","qualidade de dados, monitorização, incidentes, escalation, primeira linha de suporte")}</p>
<p><b>{t("Technical","Técnicas")}:</b> Python, JavaScript, HTML, CSS, React, Git</p>
<p><b>{t("Generative AI","IA generativa")}:</b> {t("prompt engineering, RAG, LangChain, agents, LLM fine-tuning","prompt engineering, RAG, LangChain, agentes, fine-tuning de LLMs")}</p>
<p><b>{t("Languages","Línguas")}:</b> {t("Portuguese (native), English (C1, used at work with clients)","Português (nativo), Inglês (C1, usado no trabalho com clientes)")}</p>
'''
css='''@page{size:A4;margin:12mm 16mm}.nw{white-space:nowrap}*{box-sizing:border-box}body{margin:0;font:10.5pt/1.4 Geist,system-ui,sans-serif;color:#141517}
h1{font-size:25pt;letter-spacing:-.035em;line-height:1;margin:0;font-weight:600}.role{font-size:12.5pt;font-weight:600;color:#b83800;margin:5pt 0 4pt}
p{margin:0}.w{color:#555a61}.sum{margin-top:8pt}a{color:inherit;text-decoration:none}
h2{font-size:12.5pt;font-weight:600;letter-spacing:-.015em;margin:9pt 0 4pt;padding-top:5pt;border-top:1px solid #141517;break-after:avoid}
h3{font-size:10.5pt;font-weight:600;margin:0}ul+h3{margin-top:7pt}h3,.w{break-after:avoid}b{font-weight:600}
ul{margin:2pt 0 0;padding-left:13pt}li{margin:1.5pt 0;break-inside:avoid}
html[lang=en] [lang=pt],html[lang=pt] [lang=en]{display:none}'''
open('cv/cv.html','w').write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Pedro Oliveira CV</title>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&display=swap" rel="stylesheet">
<style>{css}</style><script>document.documentElement.lang=/lang=pt/.test(location.search)?'pt':'en'</script></head><body>
{body}</body></html>''')
