<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
  <img alt="Lucas Bonavina: Full-Stack Developer e AI Engineer, criador do Taskletto" src="./assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://taskletto.app"><img src="https://img.shields.io/badge/Taskletto-taskletto.app-EA6E29?style=flat-square&labelColor=2D1405" alt="Taskletto" /></a>
  <a href="https://www.linkedin.com/in/lbonavina/"><img src="https://img.shields.io/badge/LinkedIn-lbonavina-0A66C2?style=flat-square&logo=linkedin&logoColor=white&labelColor=2D1405" alt="LinkedIn" /></a>
  <a href="https://blog.lucasbonavina.win"><img src="https://img.shields.io/badge/Blog-lucasbonavina.win-FF8D48?style=flat-square&logo=hashnode&logoColor=white&labelColor=2D1405" alt="Blog" /></a>
  <a href="https://lbonavina.github.io/"><img src="https://img.shields.io/badge/Portf%C3%B3lio-lbonavina.github.io-FBF6EE?style=flat-square&logo=github&logoColor=white&labelColor=2D1405" alt="Portfólio" /></a>
  <a href="https://ko-fi.com/lbonavina"><img src="https://img.shields.io/badge/Ko--fi-apoie-FF5E5B?style=flat-square&logo=kofi&logoColor=white&labelColor=2D1405" alt="Ko-fi" /></a>
</p>

## Sobre mim

Sou desenvolvedor full-stack há mais de 8 anos. Já liderei times, cuidei de infraestrutura e coloquei muito sistema web em produção. Hoje meu tempo vai quase todo para o **Taskletto**, um produto que eu toco de ponta a ponta: backend, apps, IA, pagamentos, lojas e marketing.

- 🔭 Trabalhando no **[Taskletto 3](https://taskletto.app)**: notas, tarefas e reuniões com IA, na web, no Windows e no Android
- 🤖 Interesse atual: IA aplicada a produto (transcrição, geração de atas, agentes e servidores **MCP**)
- 🛠️ Do PHP/Laravel ao Python/FastAPI, React e Tauri, com Docker e cloud por baixo
- ☕ Movido a café e jogos, supervisionado por 3 gatos: Eevee, Tommy e Ginger 🐱

## 🚀 Taskletto

<p>
  <a href="https://taskletto.app">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/taskletto/logo-dark.svg">
      <img alt="Taskletto" src="./assets/taskletto/logo-light.svg" height="44">
    </picture>
  </a>
</p>

**Suas reuniões viram notas e tarefas, sozinhas.** O Taskletto junta notas, tarefas e reuniões num lugar só: você grava a reunião e a IA entrega a ata com decisões, próximos passos e as tarefas já criadas.

<table>
  <tr>
    <td width="50%"><img src="./assets/taskletto/tour-recording.webp" alt="Gravação de reunião com itens de ação virando tarefas" /></td>
    <td width="50%"><img src="./assets/taskletto/tour-meeting.webp" alt="Ata de reunião com a transcrição ao lado" /></td>
  </tr>
  <tr>
    <td><b>🎙️ Grave a reunião</b>: ao parar, a IA junta suas anotações com a transcrição, escreve a ata e sugere as tarefas</td>
    <td><b>🗣️ Transcrição</b>: quem falou o quê e em que momento, com busca na conversa e perguntas à IA sobre a reunião</td>
  </tr>
  <tr>
    <td><img src="./assets/taskletto/tour-kanban.webp" alt="Tarefas em Kanban" /></td>
    <td><img src="./assets/taskletto/tour-notes.webp" alt="Editor de notas" /></td>
  </tr>
  <tr>
    <td><b>✅ Tarefas</b>: Kanban, lista, cards e calendário, com prazos, recorrência, lembretes, subtarefas e responsáveis</td>
    <td><b>📝 Notas</b>: editor com cadernos, modelos, histórico de versões, quadros de desenho e compartilhamento com o time</td>
  </tr>
</table>

🔌 E conecta com a IA que você já usa: um servidor **MCP** com OAuth 2.1 deixa o Claude, o ChatGPT e o Gemini lerem e criarem suas notas e tarefas.

<p>
  <a href="https://taskletto.app"><img src="https://img.shields.io/badge/Web-taskletto.app-EA6E29?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Web" /></a>
  <a href="https://apps.microsoft.com/detail/9P758C8BQTWK"><img src="https://img.shields.io/badge/Windows-Microsoft_Store-2D1405?style=for-the-badge" alt="Microsoft Store" /></a>
  <img src="https://img.shields.io/badge/Android-em_breve-2D1405?style=for-the-badge&logo=android&logoColor=white" alt="Android em breve" />
  <a href="https://github.com/lbonavina/taskletto-releases/releases/latest"><img src="https://img.shields.io/github/v/release/lbonavina/taskletto-releases?style=for-the-badge&label=vers%C3%A3o&color=FF8D48&labelColor=2D1405" alt="Última versão" /></a>
</p>

<details>
<summary><b>Como é feito por dentro</b></summary>
<br>

| Camada | Stack |
|---|---|
| Frontend | React 19, TypeScript, Vite, Tailwind v4, Zustand, Tiptap 3, Excalidraw |
| Apps | Tauri 2 (Windows e Android), widgets e gravação em segundo plano |
| Backend | Python, FastAPI, SQLAlchemy 2 (async), Pydantic v2, PostgreSQL |
| IA | Transcrição com identificação de falantes, geração de atas e servidor MCP (OAuth 2.1, DCR e CIMD) |
| Operação | Docker, Nginx, GitHub Actions (testes, varredura de segurança e release multiplataforma), Web Push e FCM |

O Taskletto começou como um app desktop em Laravel + NativePHP (o [repositório original](https://github.com/lbonavina/taskletto) continua aberto) e foi reescrito do zero na versão 3.

</details>

## 🧰 Tecnologias

<table>
  <tr>
    <td><b>Linguagens</b></td>
    <td>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=python%2Cphp%2Cts%2Cjs%2Cbash%2Chtml%2Ccss&theme=dark">
        <img alt="Python, PHP, TypeScript, JavaScript, Bash, HTML, CSS" src="https://skillicons.dev/icons?i=python,php,ts,js,bash,html,css&theme=light" width="321" height="40">
      </picture>
    </td>
  </tr>
  <tr>
    <td><b>Backend</b></td>
    <td>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=fastapi%2Claravel%2Cnodejs%2Cwordpress&theme=dark">
        <img alt="FastAPI, Laravel, Node.js, WordPress" src="https://skillicons.dev/icons?i=fastapi,laravel,nodejs,wordpress&theme=light" width="181" height="40">
      </picture>
    </td>
  </tr>
  <tr>
    <td><b>Front & apps</b></td>
    <td>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=react%2Cvue%2Ctailwind%2Cvite%2Ctauri&theme=dark">
        <img alt="React, Vue, Tailwind, Vite, Tauri" src="https://skillicons.dev/icons?i=react,vue,tailwind,vite,tauri&theme=light" width="228" height="40">
      </picture>
    </td>
  </tr>
  <tr>
    <td><b>Dados</b></td>
    <td>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=postgres%2Cmysql%2Credis%2Csqlite&theme=dark">
        <img alt="PostgreSQL, MySQL, Redis, SQLite" src="https://skillicons.dev/icons?i=postgres,mysql,redis,sqlite&theme=light" width="181" height="40">
      </picture>
    </td>
  </tr>
  <tr>
    <td><b>Infra & DevOps</b></td>
    <td>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=docker%2Clinux%2Cubuntu%2Caws%2Cnginx%2Cgithubactions%2Cgit&theme=dark">
        <img alt="Docker, Linux, Ubuntu, AWS, Nginx, GitHub Actions, Git" src="https://skillicons.dev/icons?i=docker,linux,ubuntu,aws,nginx,githubactions,git&theme=light" width="321" height="40">
      </picture>
    </td>
  </tr>
  <tr>
    <td><b>IA</b></td>
    <td><img src="https://img.shields.io/badge/Gemini-2D1405?style=for-the-badge&logo=googlegemini&logoColor=FF8D48" alt="Gemini" height="28"> <img src="https://img.shields.io/badge/Whisper-2D1405?style=for-the-badge" alt="Whisper" height="28"> <img src="https://img.shields.io/badge/Claude-2D1405?style=for-the-badge&logo=claude&logoColor=FF8D48" alt="Claude" height="28"> <img src="https://img.shields.io/badge/MCP-2D1405?style=for-the-badge&logo=modelcontextprotocol&logoColor=FF8D48" alt="MCP" height="28"></td>
  </tr>
</table>

## 📂 Outros projetos

| Projeto | O que é |
|---|---|
| [**zapulse**](https://github.com/lbonavina/zapulse) | API REST leve para enviar mensagens no WhatsApp via QR code, sem conta Business |
| [**moodlog**](https://github.com/lbonavina/moodlog) | Registro de humor simples, em Vue |
| [**taskletto (v1/v2)**](https://github.com/lbonavina/taskletto) | A primeira versão do Taskletto, em Laravel + NativePHP + Tiptap |

## 🐍 Contribuições

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/lbonavina/lbonavina/output/snake-dark.svg">
  <img alt="Cobrinha comendo o gráfico de contribuições" src="https://raw.githubusercontent.com/lbonavina/lbonavina/output/snake.svg">
</picture>
