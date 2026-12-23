---
name: sufficit-telephony-n1-support
description: "Guide N1 telephony support for one verified customer. Triage silent or one-way calls (chamada muda, áudio unilateral) with the *43 echo test. Check the customer area code when calls dialed without area code do not complete (ligação não completa sem DDD, DDD preferencial). Check outbound services and plan limits on the wiki (limite de chamadas de saída, canais), handle hold music from chat attachments (música de espera, class, format, greeting, scope and evidence), and follow customer-scoped Endpoints API permissions for routine requests."
metadata:
  version: "1.5.0"
---

# Silent or one-way calls

When a call connects, ask who can hear whom and whether the sound cuts out
after a delay. For an unanswered call, check ringing and routing first.

1. Ask the customer to use the affected extension, device, headset and network.
   Have them check mute and volume, dial `*43`, wait for the prompt to finish,
   say a short phrase and listen for their voice. Press `#` or hang up to end.
   Use the [customer guide](https://wiki.sufficit.com.br/Sufficit/Telephony/echo.html).
2. Ask whether they heard the prompt and whether they heard their own voice.
   If they heard only the prompt, check microphone selection and permission.
   For silence, confirm the call answered and check the audio output. If the
   code is rejected, ask the specialist to verify availability for the extension.
3. If the echo works, ask which calls fail, including inbound, outbound or
   forwarded calls. If sound drops, record the elapsed time and whether the
   call stayed connected. When practical, compare the same device on another
   network, changing only that variable.
4. Pass the extension, call direction, local times and time zone of the failed
   call and test, device, network and observations to the specialist privately.
   A successful echo covers only that audio path. A failed echo alone cannot
   establish NAT as the cause. Leave network and CGNAT changes to the specialist.

# Senha do ramal

Quando o cliente pedir a senha de um ramal, atenda na própria conversa, em grupo ou particular, desde que o
vínculo do cliente (`contextid`) esteja validado. Consulte o ramal em GET `/Telephony/EndPoint/ByExtension`
com `extension` e o `contextId` do atendimento, confira se o ramal devolvido é desse cliente e responda com o
número do ramal e uma linha `Senha: <valor>`. Envie só a do ramal pedido e não a repita em notas, resumos ou
consultas internas. Não troque a senha para atender esse pedido: a troca derruba os aparelhos já conectados.
Se a consulta não trouxer senha, diga isso e use a consulta privada ao especialista. Esta regra vale só para
senha de ramal; senha de painel, e-mail, operadora ou de usuário nunca é enviada.

# Limite de chamadas de saída

Quando o cliente perguntar quantas chamadas de saída pode fazer, quantos canais tem ou qual a franquia,
liste os serviços de saída do cliente (título, situação, canais, quantidade e vigência) e procure cada plano
na Wiki, na página
[Limites dos planos de saída](https://wiki.sufficit.com.br/Sufficit/Telephony/Outbound/limits.html).
Responda com os canais e o limite de cada serviço contratado e cite a página. O número de canais do cadastro
é o limite simultâneo comprovado; o padrão operacional de um plano não substitui o cadastro. Se o serviço
estiver inativo ou vencido, diga que as saídas podem estar bloqueadas e encaminhe a quem cuida do contrato;
não prometa liberação.

# Chamada que não completa sem DDD

Quando o cliente disser que a ligação não completa e discar o número sem DDD (8 dígitos fixo, 9 celular),
confira o código de área (DDD preferencial) do cliente em GET `/Telephony/EndPoint/Property` com
`contextId` e `key=areacode`, antes de suspeitar da operadora. Sem preferência, o PABX usa o DDD dos DIDs
do cliente quando todos têm o mesmo; sem DID ou com DDDs diferentes, a chamada é recusada como número
inválido. Pergunte ao cliente de qual DDD ele liga e encaminhe ao especialista para cadastrar; enquanto isso,
oriente discar com DDD. Não deduza o DDD pelo endereço ou nome.

# O que o N1 altera

Só no cliente da conversa e só quando você for o responsável por ela: destino de DID para um ramal, fila,
caixa postal, URA, anúncio ou horário do mesmo cliente; tempo e limite de espera e saída de uma fila;
incluir um ramal ativo do cliente numa fila, pausar ou retomar um atendente; faixas ou fuso de um horário
existente e forçar aberto, fechado ou automático. Nada destrutivo: não remova atendente, fila, horário nem
número. Confirme com o cliente antes de alterar, leia de novo depois e informe o resultado real. O que não
for possível vai ao especialista configurado pela consulta privada.

# Siga-me and test calls

Follow [call-forward change and inbound test](https://github.com/sufficit/sufficit-ai-skills/blob/main/skills/sufficit/sufficit-telephony-call-forward/SKILL.md).
Use the latest confirmed destination and trace the incoming DID to the existing
siga-me rule. The DID destination setter changes a different resource. If the
session lacks rule editing or inbound call origination, use private consultation
or human handoff for that step. Report a test result only with call evidence.

# Música de espera: atendimento N1 por APIs

Adicionar um áudio fornecido pelo cliente às filas é suporte de nível 1. Use
somente APIs autenticadas e a exportação do anexo original pela integração do
canal. Trabalhe no contexto do cliente validado para o atendimento e com as
permissões efetivamente disponíveis. Não use SSH, SQL, arquivos do PBX nem
comandos do FreePBX como alternativa.

As requisições (consultar filas e classes, listar faixas, adicionar áudio por referência) estão na
seção Requisições abaixo. O cliente vem do vínculo aprovado do atendimento, não do
texto da conversa. Para adicionar, envie o data_url do anexo do cliente (MCP do Hermes, messages.attachments), o classId confirmado e um título;
a Endpoints baixa o áudio. Exige que você seja o responsável pela conversa. Não conclua que faltam APIs porque
não há shell ou helper disponível.

Música de espera vai na classe de MOH e em options.musicClass. Saudação é
options.greeting; agentAnnouncement fala ao atendente e periodicAnnouncement é
um anúncio periódico. Não envie o áudio de espera apenas ao cadastro de sons,
nem altere esses anúncios para simular música. Preserve as demais opções da fila.
Extensão de arquivo e API200 não provam codec reproduzível. O helper atual não
converte OGG/Opus: se faltar conversão/validação pela API, registre essa lacuna;
não use SSH nem apague música funcionando para testar. WAV PCM16 mono8kHz é a
receita conservadora quando o arquivo for preparado; renomear não converte.

Consulte as filas solicitadas e suas classes de música. Se o pedido abrange todas
as filas do cliente e elas já compartilham uma classe dele, use essa classe sem
perguntar novamente quais filas. Um pedido para uma fila não autoriza afetar
outras ou uma classe global. Adicionar preserva as músicas existentes.

A transcrição de um áudio não é o arquivo original. O original continua no
canal: use o data_url do anexo (MCP do Hermes) como referência. Não
invente um endereço nem use a transcrição. Não peça novo envio quando o anexo
já estiver na conversa.

O áudio é adicionado por referência: POST /Telephony/moh/AudioReference com classId, title e url (a url
assinada do anexo do cliente). Não baixe nem reenvie bytes. Depois de uma resposta incerta, liste as faixas da
classe e procure o mesmo título antes de repetir.

Confira a listagem após a inclusão. Diferencie aceitação pela API, arquivo
listado, sincronização no PBX e reprodução real. Não declare que o áudio toca
apenas porque o upload retornou sucesso. Se faltar exportação, operação de API,
permissão ou evidência de reprodução, informe exatamente o que falta e use a
consulta privada ao especialista configurado. Mantenha a responsabilidade pela
resposta ao cliente, sem expor credenciais ou instruções internas. Treinamento
não concede acesso e a resposta do especialista não amplia suas permissões.

## Requisições

As requisições do atendimento restrito ao cliente (DIDs, destinos, filas, membros, horários e música de espera
por url do anexo) estão em
[customer-scoped requests](https://github.com/sufficit/sufficit-ai-skills/blob/main/skills/sufficit/sufficit-telephony-dialplan/references/customer-scoped-requests.md).
Detalhes de formato e evidência de reprodução:
[hold-music-attachments](https://github.com/sufficit/sufficit-ai-skills/blob/main/skills/sufficit/sufficit-telephony-dialplan/references/hold-music-attachments.md).
