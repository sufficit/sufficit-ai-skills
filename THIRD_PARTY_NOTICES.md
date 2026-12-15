# Avisos de terceiros

Este repositório espelha pacotes públicos usados pelo catálogo do Sufficit AI
Genius. A origem e o digest de cada pacote estão em
[`catalog/import-manifest.json`](catalog/import-manifest.json).

## Android Skills

- Autor: Google LLC
- Origem: <https://github.com/android/skills>
- Revisão importada: `c72942584fff970dac86ced78b367fce0c441e52`
- Licença: [Apache License 2.0](licenses/android-skills-Apache-2.0.txt)

## Google Skills

- Autor: Google LLC
- Origem: <https://github.com/google/skills>
- Revisão importada: `dbabd354ed3bba7ccd23c6be8261b24e3524d9a2`
- Licença: [Apache License 2.0](licenses/google-skills-Apache-2.0.txt)

## Modern Web Guidance

- Autor — Google Chrome e colaboradores do projeto Modern Web Guidance
- Origem — [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance/tree/f86bda736bdb4cf7391e097b74adb0c2c8b700d0/skills/modern-web-guidance)
- Revisão importada — `f86bda736bdb4cf7391e097b74adb0c2c8b700d0`
- [Licenças indicadas pelo projeto](https://github.com/GoogleChrome/modern-web-guidance/blob/f86bda736bdb4cf7391e097b74adb0c2c8b700d0/README.md#license)
  para o software ([Apache 2.0](licenses/google-skills-Apache-2.0.txt)) e para
  a documentação e os guias ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)).

O [pacote](skills/googlechrome/modern-web-guidance/SKILL.md) preserva as instruções e
os guias originais sem alterações. Parte da documentação deriva do
[MDN Web Docs](https://developer.mozilla.org/) por colaboradores da Mozilla e
das especificações do [W3C](https://www.w3.org/), do [WHATWG](https://whatwg.org/)
e da [IETF](https://www.ietf.org/).

## Refero Skill

- Autor: Refero
- Origem: <https://github.com/referodesign/refero_skill>
- Revisão importada: `a9b54a3e62a6391f5f5ab7a20e4ddb32fb79a27d`
- Licença: [MIT](licenses/refero-skill-MIT.txt)

## Unslop

- Autor: Damir Sokolovsky ([@heydamir](https://x.com/heydamir))
- Origem: <https://github.com/heydamir/unslop>
- Revisão importada: `620163eedb3529d9cd23a3994ed8d287d06f760d`
- Licença: [CC BY 4.0](licenses/unslop-CC-BY-4.0.txt)
- Pacote `unslop` espelhado sem alterar os arquivos do autor; `skill-card.md` e
  `release.json` são metadados da Sufficit. As referências
  `anti-slop-polish.md` e `before-after-video.md` do `sufficit-frontend` são uma
  adaptação resumida do método, com crédito e link para a origem.

## ARTEMIS

- Autor: Google LLC
- Origem: <https://github.com/google/artemis>
- Revisão consultada: `351ca84`
- Licença: [Apache License 2.0](licenses/google-skills-Apache-2.0.txt) (mesmo texto)
- Nenhum arquivo espelhado. A referência `recovery-and-timing.md` do
  `device-ui-android` adapta, com texto próprio, as regras de teste do
  `mcp_server/rules.md` (incidente aberto até um sucesso, interface transitória,
  latência do modelo nas esperas, diagnóstico em ordem de dependência), com
  crédito e link para a origem. O `android-device-testing` adapta, também com
  texto próprio, a exploração antes de escrever o teste, a escolha de aparelho e
  o padrão de localizador semântico com coordenada de reserva.

## Awesome Gamedev Agent Skills

- Autor: Abhishek Barali e colaboradores do awesome-gamedev-agent-skills
- Origem: <https://github.com/gamedev-skills/awesome-gamedev-agent-skills>
- Revisão importada: `93d39af1870675611f2542b4aa417cd42b2314a0`
- Licença: [Apache License 2.0](licenses/gamedev-skills-Apache-2.0.txt); [NOTICE](licenses/gamedev-skills-NOTICE.txt)
- 26 pacotes espelhados sem alterar os arquivos dos autores, em `skills/gamedev`:
  as 15 disciplinas, os 9 gêneros e os fluxos `prototype-fast` e `game-docs`.
  Os pacotes de motores (Godot, Unity, Unreal, Roblox, web e outros), o roteador
  e os fluxos de publicação em lojas não foram importados.

## MikroTik RouterOS Skills

- Autor: tikoci; adaptação e ampliação por Sufficit
- Origem: <https://github.com/tikoci/routeros-skills>
- Revisão consultada: `aa007fb1a1ba85433e1e8e7a368b939fde044eec`
- Licença: [MIT](skills/mikrotik/routeros-management/LICENSE)

## Instagram Agent Skill

- Autor: Jake Schincariol; adaptação por Sufficit
- Origem: <https://github.com/Jakeschincariol/instagram-agent-skill>
- Revisão consultada: `d03c56bb598be770c60b201f94237e5d1a4268a6`
- Licença: [MIT](skills/meta/instagram/instagram-caption/LICENSE)
- Pacotes: `instagram-caption`, `instagram-audit` e `instagram-reel`. A rubrica de
  `instagram-profile-setup` usa a mesma ideia de pontuação, com texto e pesos próprios.

## Skills Sufficit

- Autor: Sufficit
- Origem: repositórios Sufficit indicados no manifesto de importação
- Licença: [MIT-0](licenses/sufficit-skills-MIT-0.txt)

## Referência da API do QuePasa

- Autor: projeto QuePasa (nocodeleaks); cópia integral, sem adaptação
- Origem: <https://quepasa-axu.pages.dev/skills/quepasa-api/SKILL.md>, skill que o próprio QuePasa gera a partir do código
- Revisão consultada: `1a8288484e56ed636f4c7eebe2a4ddbc4fdc33e9` (QuePasa `5.26.1125.1212`)
- Licença: MIT No Attribution
- Pacote: `quepasa-api`, arquivos em `references/api/`.

Os nomes e conteúdos de terceiros permanecem atribuídos aos respectivos
autores. A inclusão neste espelho não altera suas licenças.

## Local English-language adaptations

Sufficit translated package instructions, supporting references, and discovery
metadata into English in October 2026. Upstream author, license, source URL, and
pinned revision remain unchanged. Updated package versions and content digests
identify these local adaptations; they do not claim a new upstream release.
The Refero change translates its Sufficit-maintained discovery card; its upstream
English instructions and reference materials remain unchanged.
