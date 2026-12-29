---
name: sufficit-telephony-portability
description: "Handle phone numbers (DID) that leave the current carrier at Sufficit. Use for portabilidade de saída, portout, linha portada, número que saiu, mudança interna de operadora, apagar DID ou quarentena de número. Decides whether to keep, remove or quarantine the number, then closes the service. Not for sales questions about bringing a number in."
metadata:
  version: "1.0.0"
  author: "Sufficit"
---

# Portabilidade de números (DID)

Descubra primeiro **quem vai administrar o número depois da mudança**. É isso
que decide o que fazer com o cadastro.

| Situação | O que fazer com o DID |
| --- | --- |
| **Mudança interna**: a Sufficit planejou levar o número de uma operadora do nosso portfólio para outra | Manter o cadastro, o cliente e o destino. Trocar a operadora e testar a chegada das chamadas |
| **Saída do cliente**: ele levou o número para uma operadora administrada por ele | Remover do sistema. Sem quarentena e sem backup |
| **Desistência**: o cliente não quer mais o número e não houve portabilidade | Quarentena. Só pedir o cancelamento à operadora com evidências e autorização do gestor |

O nome da operadora de destino não basta para decidir: um cliente pode contratar
por conta própria uma operadora que também está no nosso portfólio. Procure o
planejamento interno ou pergunte ao gestor. Na dúvida, mantenha o cadastro.

## Confirme que o número já saiu

Pedido, liberação e data agendada não provam a saída; a operadora pode remarcar
várias vezes. Enquanto o número ainda recebe chamadas por nós, remover o cadastro
derruba o atendimento do cliente. Antes de remover, tenha uma destas provas:

- confirmação da operadora de que a portabilidade foi concluída;
- chamadas diárias que pararam de vez depois da liberação, sem outra explicação
  (falha de tronco, cliente desligado);
- afirmação do gestor de que o número já foi portado.

## Remova o número que saiu

Use a API com o usuário autenticado; ela exige papel de administrador. Nunca
apague por SQL. Confirme os caminhos no contrato publicado, pela skill
`sufficit-api`.

1. Leia o DID com `GET /Telephony/DID/ById?id={didId}` e confira os dígitos
   completos e o cliente.
2. Remova com `DELETE /Telephony/DID/ById?id={didId}&reason={motivo}`,
   **enquanto o DID ainda está no cliente**. O registro guarda o cliente que
   estiver no cadastro nesse momento; se ele for desvinculado antes, o registro
   fica sem cliente.
3. Escreva o motivo em até 120 caracteres: portabilidade de saída, operadora de
   destino, data da última chamada e número do atendimento. Textos longos são cortados.
4. Leia de novo: `204` confirma que o DID não existe mais.
5. Confira a remoção em `GET /Logging/Events?reference={dígitos completos}`, com
   `timestamp.start`, `timestamp.end` (UTC) e `limit`.

Não faça cópia do cadastro nem anotação de quarentena. O registro da remoção
fica guardado por 10 anos, e o histórico de chamadas e os processos de portabilidade
continuam no sistema. Isso basta para rastrear um problema futuro.

## Encerre a parte comercial

A remoção do DID não cancela serviço nem cobrança.

1. Veja quais serviços dependiam do número. Se o cliente continua com outros
   números ou ramais, encerre só o que se refere ao que saiu.
2. Use a data em que a portabilidade foi **efetivada**, não a do pedido nem a
   agendada. Até esse dia ele continua cliente e recebe chamadas: serviço ativo e
   mensalidades lançadas normalmente. Sem confirmação escrita da operadora, use
   o dia da última chamada recebida, se as chamadas diárias pararam de vez ali.
   O mês já pago fica, sem devolução.
3. Se um mês novo começou entre o pedido e a efetivação, ele é devido. Dispensar
   essa cobrança, por parceria, é decisão do gestor para aquele cliente: pergunte
   antes, nunca dispense por conta própria.
4. Se não restar serviço ativo, marque também o cliente como cancelado, com a
   mesma data. Cancelar os serviços não muda a situação do cliente.
5. Confira o saldo e os meses pendentes. O cancelamento anula sozinho o mês sem
   débito que começa na data de encerramento ou depois; o mês iniciado antes
   continua devido. Se sobrar algo diferente disso, informe o gestor e não lance
   crédito nem boleto para compensar.

## Conclua a mudança interna

Mantenha cliente, destino e histórico. Registre a nova operadora e teste a
chegada por ela: chamada que ainda entra pela operadora antiga não conclui a
mudança. Não remova o DID nem o coloque em quarentena.

## Relate o resultado

Diga qual das três situações se aplica, a prova de que o número saiu, o que foi
removido ou mantido e o que ficou pendente. Só diga que removeu depois da
releitura.
