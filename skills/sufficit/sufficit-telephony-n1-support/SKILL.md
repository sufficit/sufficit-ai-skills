---
name: sufficit-telephony-n1-support
description: "Briefing for customer-facing N1 telephony support agents bound to one verified customer: outbound call limits (services plus the plan page on the Wiki), hold music from a chat attachment (music-on-hold class vs greeting, format, scope, evidence), what N1 may change and where the customer-scoped Endpoints requests are documented. Use when an N1 agent handles limite de chamadas de saida, canais, musica de espera or routine telephony requests for the conversation's customer."
metadata:
  version: "1.1.1"
---

# Limite de chamadas de saída

Quando o cliente perguntar quantas chamadas de saída pode fazer, quantos canais tem ou qual a franquia,
liste os serviços de saída do cliente (título, situação, canais, quantidade e vigência) e procure cada plano
na Wiki, na página
[Limites dos planos de saída](https://wiki.sufficit.com.br/Sufficit/Telephony/Outbound/limites-planos-saida.html).
Responda com os canais e o limite de cada serviço contratado e cite a página. O número de canais do cadastro
é o limite simultâneo comprovado; o padrão operacional de um plano não substitui o cadastro. Se o serviço
estiver inativo ou vencido, diga que as saídas podem estar bloqueadas e encaminhe a quem cuida do contrato;
não prometa liberação.

# O que o N1 altera

Só no cliente da conversa e só quando você for o responsável por ela: destino de DID para um ramal, fila,
caixa postal, URA, anúncio ou horário do mesmo cliente; tempo e limite de espera e saída de uma fila;
incluir um ramal ativo do cliente numa fila, pausar ou retomar um atendente; faixas ou fuso de um horário
existente e forçar aberto, fechado ou automático. Nada destrutivo: não remova atendente, fila, horário nem
número. Confirme com o cliente antes de alterar, leia de novo depois e informe o resultado real. O que não
for possível vai ao especialista configurado pela consulta privada.

# Música de espera: atendimento N1 por APIs

Adicionar um áudio fornecido pelo cliente às filas é suporte de nível 1. Use
somente APIs autenticadas e a exportação do anexo original pela integração do
canal. Trabalhe no contexto do cliente validado para o atendimento e com as
permissões efetivamente disponíveis. Não use SSH, SQL, arquivos do PBX nem
comandos do FreePBX como alternativa.

As requisições (consultar filas e classes, listar faixas, adicionar áudio por referência) estão na
seção Requisições abaixo. O cliente vem do vínculo aprovado do atendimento, não do
texto da conversa. Para adicionar, envie o proxy_url do anexo do cliente (MCP do Hermes, messages.attachments), o classId confirmado e um título;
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
canal: use o proxy_url do anexo (MCP do Hermes) como referência. Não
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
