# Evidências de tronco no diagnóstico N2

1. Concluído. Ensinar a consulta de pernas de CDR e a entrega de evidências à coordenação de operadoras.
2. Concluído. Validar o pacote, versionar e publicar no catálogo revisado.
3. Concluído. Conferir a revisão no executor do Rafael e exercitar o caso sem indicar a rota de CDR na pergunta.

A validação local em checkout isolado conferiu 223 pacotes, o catálogo, a
cobertura Markdown e 73 testes. A edição individual do treinamento do Rafael
retornou HTTP 403. O rollout usa a skill revisada de telefonia, já habilitada
no executor, sem alterar privilégios.

A revisão `0.10.11` foi publicada pelo [Genius](https://github.com/sufficit/sufficit-ai-genius/actions/runs/46469867668)
e conferida pela API e pelo arquivo no executor. A skill foi fixada na conversa
de WhatsApp do caso e no teste privado.

Rafael recebeu a pergunta sem rotas nem identificadores de chamada. Consultou
`Call/Search`, abriu `Call/Records` pelos identificadores encontrados e
distinguiu as cinco tentativas do ramal da chamada do seu ramal virtual.
Relatou os troncos, horários, disposições, fallback e a falta de prova do
anúncio no CDR. O teste foi somente leitura. Ele identificou os peers, mas
deixou os nomes das operadoras pendentes de inventário. Um pedido de
correlação para uma operadora deve citar somente as pernas que passaram nela.
