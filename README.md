# Sufficit AI Skills

Espelho público e versionado de 260 skills preparadas para o catálogo v2 do
Sufficit AI Genius. A publicação no Genius depende de sincronizar uma revisão
imutável deste repositório. Os pacotes mantêm instruções e recursos sob demanda; o
manifesto registra a origem, a revisão, a autoria, a licença e o digest de cada
conteúdo importado.

## Skills

| Coleção | Quantidade | Origem |
| --- | ---: | --- |
| Android | 37 | `android/skills`, Apache-2.0 |
| Google | 127 | `google/skills`, Apache-2.0 |
| Google Chrome | 1 | `GoogleChrome/modern-web-guidance`, Apache-2.0 e CC BY 4.0 |
| Refero | 1 | `referodesign/refero_skill`, MIT |
| Unslop | 1 | `heydamir/unslop`, CC BY 4.0 |
| Matt Pocock | 1 | `mattpocock/skills`, MIT |
| MikroTik | 1 | `tikoci/routeros-skills` (adaptação Sufficit), MIT |
| Hermes | 2 | `Sufficit`, MIT-0 |
| Game development | 26 | `gamedev-skills/awesome-gamedev-agent-skills`, Apache-2.0 |
| Sufficit | 39 | Sufficit, MIT-0 |
| Sufficit / Fleet | 2 | Sufficit, MIT-0 |
| Asterisk | 1 | Sufficit, MIT-0 |
| Images | 1 | Sufficit, MIT-0 |
| Meta / Instagram | 3 | Sufficit, MIT-0 |
| Meta / Instagram (adaptação) | 3 | `Jakeschincariol/instagram-agent-skill` (adaptação Sufficit), MIT |
| Meta | 2 | Sufficit, MIT-0 |
| Videos | 3 | Sufficit, MIT-0 |
| Asaas | 5 | Sufficit, MIT-0 |
| QuePasa | 2 | Sufficit, MIT-0 |
| IXC | 1 | Sufficit, MIT-0 |
| MetaTrader | 1 | Sufficit, MIT-0 |

As skills ficam em [`skills/android`](skills/android),
[`skills/asaas`](skills/asaas),
[`skills/google`](skills/google), [`skills/hermes`](skills/hermes), [`skills/images`](skills/images),
[`skills/ixc`](skills/ixc),
[`skills/meta`](skills/meta),
[`skills/metatrader`](skills/metatrader), [`skills/mikrotik`](skills/mikrotik), [`skills/quepasa`](skills/quepasa),
[`skills/refero`](skills/refero),
[`skills/unslop`](skills/unslop),
[`skills/videos`](skills/videos) e
[`skills/sufficit`](skills/sufficit).
As skills exclusivas do Fleet ficam em [`skills/sufficit/fleet`](skills/sufficit/fleet).
[Registro da organização das skills do Fleet](docs/activities/202611261507-fleet-skill-namespace.md).

O snapshot importado está em [`catalog/upstream-v2.json`](catalog/upstream-v2.json)
e a correspondência verificável em
[`catalog/import-manifest.json`](catalog/import-manifest.json).
O [índice de skills](catalog/SKILLS.md) lista cada pacote com link para o
seu `SKILL.md`.

Cada arquivo de uma skill de autoria ou coautoria da Sufficit pode ter
**até 400 linhas**. Ao dividir uma referência, mantenha o caminho original
como índice por assunto, com links relativos e um caminho de volta em cada
página. O [validador](scripts/validate.py) verifica o limite também em scripts
e dados. Consulte os índices de [vendas](skills/sufficit/sufficit-api/references/sales.md),
[IXC](skills/ixc/api/SKILL.md#start-here) e [QuePasa](skills/quepasa/api/SKILL.md#complete-api-reference).

A [Modern Web Guidance](skills/googlechrome/modern-web-guidance/SKILL.md) reúne
217 guias de HTML, CSS e JavaScript para consultar durante o desenvolvimento.
Para testar, peça ao agente que use `modern-web-guidance` para verificar
se uma landing page baixa o áudio antes de o visitante tocar em Reproduzir.
O [guia de áudio e vídeo](skills/googlechrome/modern-web-guidance/guides/performance/lazy-load-video-and-audio.md)
está disponível localmente. A busca via CLI usa Node.js 22 ou superior e
precisa de acesso ao npm na primeira execução.

A [skill de capacidade de executores](skills/sufficit/run/sufficit-executor-capacity/SKILL.md)
orienta o ajuste da cota pessoal no Run, de CPU, RAM e disco por executor Genius
e de perfis de capacidade no Fleet.
[Registro da entrega](docs/activities/202612031331-executor-capacity-skill.md).

O catálogo distribuído pelo Genius fixa cada pacote em um commit completo.
Alterações em `main` não substituem silenciosamente uma versão já revisada ou
instalada. Consulte [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) para
autoria e licenças.

A skill `software-development` possui instalação vinculada para Codex e conferência
de versão remota: [pacote](skills/sufficit/software-development/SKILL.md).
The [development guidance update](docs/activities/202611261500-software-development-line-limit.md) records the 400-line default and unit test integration.

A skill [`dotnet-csharp`](skills/sufficit/dotnet-csharp/SKILL.md) orienta mudanças em C#/.NET
para passar no CI na primeira vez: compilar os projetos de teste afetados, manter testes
vermelhos compiláveis, rodar os gates do repositório e alinhar versões de pacotes.

O [plano de respostas curtas](docs/PLAN-CHAT-REPLY-LENGTH.md) registra a política de mensagens de chat.

A skill [`clear-technical-writing`](skills/sufficit/clear-technical-writing/SKILL.md) orienta escrita técnica
clara, com adaptação em português e distinção entre revisão editorial e conformidade
com o padrão inglês. É uma adaptação independente da Sufficit.
Delivery: [support chat readability](docs/activities/20261030-chat-readability.md).

A skill [`sufficit-chat-writing`](skills/sufficit/sufficit-chat-writing/SKILL.md) é a fonte única do
tamanho, do layout e da marcação das mensagens de chat (WhatsApp, Instagram, Telegram, chat do site,
grupos do Fleet e respostas pelo Hermes, que converte Markdown para cada canal).
Entrega: [skill de escrita para chat](docs/activities/202611302130-sufficit-chat-writing.md).

A skill [`sufficit-sales`](skills/sufficit/sufficit-sales/SKILL.md) orienta o atendimento
comercial por voz e chat a quem procura a Sufficit. Usa a
[wiki](skills/sufficit/sufficit-wiki/SKILL.md) para explicar os recursos de telefonia e
reserva as condições de cada proposta para consulta comercial. Para buscar
empresas em fontes públicas, use [`sufficit-prospect-qualify`](skills/sufficit/sufficit-prospect-qualify/SKILL.md).

The [`instagram-video-download`](skills/meta/instagram/instagram-video-download/SKILL.md) skill saves Instagram
videos locally with yt-dlp and verifies the resulting media streams. The
[`video-transcribe`](skills/videos/video-transcribe/SKILL.md) skill turns local videos or audio into a
Markdown transcript with Whisper and ffmpeg. The
[`call-recording-analysis`](skills/videos/call-recording-analysis/SKILL.md) skill turns a call recording
(audio or screen video) into telecom evidence: tone frequency and cadence, announcements and on-screen call state. The
[`instagram-profile-setup`](skills/meta/instagram/instagram-profile-setup/SKILL.md) skill audits and writes
searchable, converting Instagram business profiles and covers a new account's first steps;
[`instagram-profile-manage`](skills/meta/instagram/instagram-profile-manage/SKILL.md) reads the live profile and
applies approved changes through the cheapest working channel;
[`instagram-caption`](skills/meta/instagram/instagram-caption/SKILL.md) writes and lints captions in Portuguese or
English; [`instagram-audit`](skills/meta/instagram/instagram-audit/SKILL.md) ranks published posts against the
account's own median and separates hook problems from profile problems;
[`instagram-reel`](skills/meta/instagram/instagram-reel/SKILL.md) writes Reel scripts with a timed beat sheet and
a per-brand voice file.

The [`hermes-api`](skills/hermes/api/SKILL.md) skill discovers the Hermes helpdesk API from the
server's own OpenAPI document and calls it as the agent's own user (profile, avatar,
conversations, private notes); [`hermes-triage`](skills/hermes/triage/SKILL.md) routes
conversations to the right team with private notes, never replying to customers.
The [Hermes Kanban API guide](skills/hermes/api/references/kanban.md) covers board operations and the plugin routes omitted from the public OpenAPI.
The [Kanban documentation activity](docs/activities/202611181054-hermes-kanban.md) records the contract review and validation.
The [Hermes connection activity](docs/activities/202611161205-hermes-token-onboarding.md) records token onboarding and tablet acceptance.

The [`ixc-api`](skills/ixc/api/SKILL.md) skill calls an ISP's IXC Provedor (IXCSoft) webservice across
every module — customers and contracts, receivables, tickets and service orders, Radius and fiber, inventory and
administration — with safe write rules, plus a tool pack for Sufficit Fleet voice and chat agents.

The [`quepasa-api`](skills/quepasa/api/SKILL.md) skill calls the QuePasa API as a
client; [`quepasa-production`](skills/quepasa/production/SKILL.md) operates Sufficit's
production QuePasa (health, session diagnosis, re-pair, dead-letter replay, rollout and
rollback) and lists the grant each task needs.


The [seo-geo](skills/sufficit/seo-geo/SKILL.md) skill diagnoses
incorrect shared-link images and improves landing-page identity, conventional SEO
and AI search eligibility (SEO, GEO and AEO) using dated primary sources.
Execution record: [landing discovery delivery](docs/activities/202610262106-landing-discovery.md).

## Skill language

Write all skill instructions, supporting documentation, cards, and agent metadata
in English. Catalog descriptions must also be English. Preserve API identifiers,
commands, and exact UI labels or provider messages when translating would make
instructions inaccurate; explain those literals in English. This package-language
rule does not override a user's requested response language.

Refinement record: [SEO/GEO naming and scope](docs/activities/202610271100-seo-geo.md).

The [Asterisk dialplan skill](skills/asterisk/dialplan/SKILL.md) defines English authoring, literal TAB indentation, context comments and change headers.
Delivery: [dialplan skill](docs/activities/20261028-asterisk-dialplan-skill.md).

The [ISP customer support skill](skills/sufficit/isp-customer-support/SKILL.md)
provides a scenario-based manual for internet-provider service teams, including
repeat faults, disputed visits, installation checks and invoice delivery.

Delivery: [ISP support manual and artifact cleanup](docs/activities/202611031032-isp-customer-support.md).

Delivery: [legacy renewal guidance](docs/activities/20261103-legacy-renewal-guidance.md).

The [AI labeling skill](skills/sufficit/sufficit-ai-labeling/SKILL.md) holds the criteria and procedure to label the Sufficit AI labeling queue (`/api/labeling/items`; public overview in the [wiki](https://wiki.sufficit.com.br/Sufficit/AI/labeling.html)), so people and agents train Sufficit's own models together; unlabelled items expire in 24 hours.

The [campaigns skill](skills/sufficit/sufficit-campaigns/SKILL.md) operates outreach campaigns through the corporate API, which has no management screen. Activating a voice campaign places real calls, so it requires an explicit request and confirmation.

The [company cash book skill](skills/sufficit/sufficit-company-cash-book/SKILL.md) keeps every receipt and expense of the company money (partners' personal expenses included), recurring bills and bank statement imports through the corporate API, which has no screen yet.

The [document OCR skill](skills/sufficit/sufficit-document-ocr/SKILL.md) is the single path for reading PDFs and images (statements, card invoices, bills) through the Sufficit AI `document_ocr` tool, with mandatory reconciliation against the document's own totals.

The [Identity temporary token skill](skills/sufficit/sufficit-identity-temporary-token/SKILL.md) gets a short-lived Identity management token through the `management_token_link` MCP tool: one pre-filled confirmation link, and the user pastes the token back in the chat. It also covers user tokens with a specific scope through `user_token_request` / `user_token_poll` (device authorization run by Identity).

The [support skill](skills/sufficit/sufficit-support/SKILL.md) is the two-way channel between a customer company and Sufficit (issues, improvements, questions and Sufficit's requests); every customer skill points to it.

The [wiki skill](skills/sufficit/sufficit-wiki/SKILL.md) searches the public
Sufficit wiki through its Pagefind index (bundled Node script, browser evaluation
or web search) so agents read and cite the canonical public page before
explaining a product rule.
[Activity record](docs/activities/202611301100-sufficit-wiki-skill.md).
Its script depends on the wiki's Pagefind publishing; the wiki lists every
consumer in [Quem depende da wiki](https://github.com/sufficit/sufficit-wiki/blob/main/AGENTS.md#quem-depende-da-wiki)
and runs the script after each publication.

The [voice agents skill](skills/sufficit/sufficit-voice-agents/SKILL.md) lets a customer company build and operate its own Sufficit voice agents through the APIs (ElevenLabs agent, SIP number, virtual extension, training publication, test calls), including how to check for and apply updates of the skill itself.

The [telephony low-balance alert workflow](skills/sufficit/sufficit-api/references/low-balance-alerts.md)
resolves an initial threshold and primary notification destination from customer
evidence before asking optional preference questions.
Delivery: [low-balance alert training](docs/activities/20261105-low-balance-alert-training.md).
Device evidence: [tablet acceptance](docs/activities/20261105-low-balance-tablet-acceptance.md).
Open acceptance blockers: [tablet test plan](docs/PLAN-LOW-BALANCE-TABLET-TEST.md).

A [skill de relatórios de telefonia](skills/sufficit/sufficit-telephony-reports/SKILL.md)
orienta o acesso do cliente pelo portal, a geração via API e a exportação Excel.
[Acesso ao relatório de ligações tarifadas](docs/activities/202611181113-telephony-report-portal-link.md).
[Período da última recarga no relatório](docs/activities/202611181121-telephony-report-recharge-link.md).
[Contrato de datas dos relatórios](docs/activities/202611181157-report-range-contract.md).
[Carregamento automático e geração em segundo plano](docs/activities/202611181905-telephony-report-jobs-skill.md).

[Gestão de filas pela API nas skills de telefonia](docs/activities/202611191520-queue-api-skills.md).
[Extension NAT and video](docs/activities/202611191545-extension-nat-and-video.md).
[Extension channel variables](docs/activities/202611211500-extension-channel-variables.md).

Delivery: [github-cli 1.3.0 — repositories through workspace_clone](docs/activities/202612071930-github-cli-workspace-clone.md).

Declared package versions are copied into the reviewed catalog by
`scripts/catalog_versions.py`; CI checks that they match `SKILL.md` metadata.
Packages without a declared version stay unversioned; a Git revision is provenance,
not a substitute for a semantic version.

Delivery: [inbound route lookup guidance and retest](docs/activities/20261109-inbound-route-guidance.md).

Delivery: [chronology in support replies](docs/activities/20261109-support-chronology.md).

Delivery: [customer WhatsApp number diagnostics](docs/activities/20261109-quepasa-number-diagnostics.md).

Delivery: [QuePasa linked-device limit in call diagnostics](docs/activities/202611101640-quepasa-linked-device-limit.md).

Delivery: [customer preferred due-day guidance](docs/activities/202611091706-customer-preferred-due-day.md).

Delivery: [customer preference without checkout](docs/activities/202611091743-independent-customer-payment-preference.md).

Training: [customer telephony onboarding](skills/sufficit/sufficit-telephony-extensions/references/customer-onboarding.md).
Delivery: [N2 call route evidence and executor validation](docs/activities/202611301412-n2-call-route-evidence.md).

Delivery: [telephony onboarding and domain access](docs/activities/202611101100-telephony-onboarding-access.md).

Delivery: [onboarding defaults](docs/activities/202611101144-onboarding-defaults.md).

Device-management guidance is tracked in the [provisioning skill rollout](docs/activities/202612021805-device-provisioning.md).

The [telephony credit workflow plan](docs/PLAN-TELEPHONY-CREDIT-WORKFLOW.md) tracks the agent guidance for credit purchases, commitments and service-history preservation.

The [commercial session handoff plan](docs/PLAN-COMMERCIAL-SESSION-HANDOFF.md) tracks the November 2026 reconciliation guidance and verified delivery.

Delivery: [PJSIP registration guidance](docs/activities/202611121037-pjsip-registration-guidance.md).

Delivery: [FreePBX extension reload](docs/activities/202611121045-freepbx-extension-reload.md).

Registro de entrega: [validade de contratos recorrentes](docs/activities/202611121436-recurring-contract-validity.md).

Delivery: [Rafael device-model and call-evidence review](docs/activities/202611121506-rafael-model-and-call-evidence.md).

Delivery: [Provisioning with an inferred model](docs/activities/202611121511-provisioning-model-inference.md).

Delivery: [PJSIP-first provisioning training](docs/activities/202611121537-pjsip-first-training.md).

A skill [sufficit-service-reconciliation](skills/sufficit/sufficit-service-reconciliation/SKILL.md)
orienta consolidação, continuidade das competências e emissão financeira, com
verificação somente leitura de capturas reais antes/depois.

Entrega: [skill de reconciliação e aceite independente](docs/activities/202611141900-service-reconciliation-skill.md).

Training delivery: [inbound diagnostic update](docs/activities/202611160844-rafael-inbound-diagnostic-training.md).

Diagnostic follow-up: [call correlation](docs/activities/202611160924-rafael-call-correlation.md).

The [youtube-video-understand](skills/videos/youtube-video-understand/SKILL.md) skill combines complete
timestamped YouTube/local transcripts with frame inspection at arbitrary times.
Delivery: [video understanding](docs/activities/202611161526-video-understanding.md).

Delivery: [YouTube naming and tablet acceptance](docs/activities/202611161700-youtube-tablet-acceptance.md).

Delivery: [YouTube runtime plugin](docs/activities/202611161915-youtube-runtime-plugin.md).

- [Optional native integration plugins](docs/activities/202611162231-optional-integration-plugins.md) — installation/discovery updates for Genius.

[Registro da consolidação da main](docs/activities/202611182023-skills-main-consolidation.md).

[Diagnóstico de filas por nó e confirmação do atendimento](docs/activities/202611231310-queue-diagnostic-training.md).

[Meta Business asset verification](docs/activities/202611271250-meta-business-asset-verification.md).

The [game character clothing skill](skills/sufficit/game-character-clothing/SKILL.md)
covers garment fit, fabric materials, secondary motion, and in-game review.
[Activity record](docs/activities/202611291856-game-character-clothing-skill.md).

The [Sufficit.Graphics skill](skills/sufficit/sufficit-graphics/SKILL.md) shows how to build Blazor 3D views with
the `Sufficit.Graphics` library: loading glTF, live scene changes, animation, picking, lighting, compressed assets
and the case of a browser without WebGPU.
[Activity record](docs/activities/202611292010-sufficit-graphics-skill.md).

[Clothing motion guidance update](docs/activities/202611291925-clothing-motion-guidance.md).

The [game character locomotion skill](skills/sufficit/game-character-locomotion/SKILL.md)
covers movement response, jump phases, controller and touch input, licensed
pose sources, and validation on a fixed simulation step.
[Activity record](docs/activities/202611292041-game-character-locomotion-skill.md).

The [game development skill](skills/sufficit/game-development/SKILL.md) is the entry point for game
work: it sets the order of work and points to the 26 genre, discipline and workflow skills mirrored
unchanged from `gamedev-skills/awesome-gamedev-agent-skills` under [`skills/gamedev`](skills/gamedev).
[Activity record](docs/activities/202611302200-game-development-skills.md).
