# IXC accounts and payables

[Module index and precautions](financial.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Confirm the title IDs, values and dates before changing the books.

## `fn_carteira_cobranca` — billing wallets (Carteira de cobrança)
Operations: list / insert / update / delete. Bank/gateway configuration behind boletos and PIX (bank agreement,
nosso número counters, interest/fine, gateway tokens). Read-only for agents; editing breaks billing. Contains
secrets (gateway tokens, PIX client secret, certificates) — never print them.

| Field | Meaning | Values / notes |
|---|---|---|
| `descricao` | name | REQ |
| `id_conta` | bank/cash account | → `contas`; REQ |
| `tipo_recebimento` | method | same list as `fn_areceber` (default `Boleto`) |
| `registrado` | registered boleto | `S`/`N`; REQ |
| `ativo` | `S`/`N`; REQ | |
| `filial_id` | branch | → `filial` |
| `lancamento_tarifa` | when the bank fee is posted | `L` Na data do pagamento, `C` Na data do crédito; REQ |
| `tipo_carteira` | `1` Simples, `2` Vinculada, `3` Caucionada, `4` Vendor, `5` ECR | |
| `jurop`, `jurov`, `jurop_mes`, `multap`, `multav` | interest/fine percent / value | used by `get_boleto` `juro`/`multa` and `calcula_juros_multa` |
| `desconto_p`, `desconto_v`, `desconto_condicional_*`, `desconto_proporcional` | discounts | |
| `dias_vencimento_fatura`, `dias_limite_pagamento_apos_vencimento` | days | defaults 1 / 90 |
| `gateway_nome` | gateway | e.g. `fortunus`=Efí, `widepay`, `boleto_facil`=Juno, `credi_sis`, `galaxPay`=Cel payments, `sicoobApi`, `sicrediApi`, … |
| `gera_pix_gateway`, `enviar_cobranca_pix_whatsapp` | PIX via gateway, send PIX by WhatsApp | `S`/`N` |
| `pix_gateway` | PIX provider | `GN` Efí, `MB` modobank, `SB` Sicoob, `ST` Santander, `BB` Banco do Brasil |
| `pix_modalidade` | `I` Imediata, `C` Cobrança | |
| `pix_ambiente` | `H` Homologação, `P` Produção | |
| `tipo_chave_pix` | `CPF_CNPJ`, `CELULAR`, `EMAIL`, `ALEATORIA`, `COPIA_E_COLA` | |
| `utiliza_pix_recorrente` | PIX Automático | `S`/`N` |
| `tipo_baixa` | how partial/over payment is handled | `D` Desconto, `P` Incluir na próxima fatura (contratos), `B` Baixa parcial |
| `pedido_baixa_automatico*`, `baixa_automatica*` | automatic write-off rules | insert REQ: `pedido_baixa_automatico_recorencia_cartao`, `filtra_inicio_nn` |

## `contas` — cash and bank accounts (Contas)
Operations: list / insert / update / delete. Where money lands (`conta_` in receipts/payments).

| Field | Meaning | Values |
|---|---|---|
| `conta` | name | REQ |
| `tipo_conta` | `C` Caixa, `B` Banco, `D` Dividendos | REQ |
| `data_abertura`, `saldo_abertura` | opening date / balance | date REQ |
| `id_planejamento` | analytical account | → `planejamento_analitico`; REQ |
| `filial_padrao` | default branch | → `filial`; REQ |
| `permitir_pag_saldo_negativo` | allow payment with negative balance | `S`/`N`; REQ |
| `ativo` | REQ | |
| `cod_banco`, `agencia(_dv)`, `numero_conta(_dv)`, `modalidade_conta` | bank data | modalidade `CONTA_CORRENTE` / `CONTA_PAGAMENTO` |
| `integration_name`, `integration_environment`, `integration_client_id/secret` | bank API integration (`modobank`) | env `H` Homologação / `P` Produção; secrets |

## `condicoes_pagamento` — payment terms (Condições de pagamento)
Operations: list / insert / update / delete. Required by the renegotiation wizard (`id_condicao_pagamento`).

| Field | Meaning | Values |
|---|---|---|
| `nome` | name | REQ |
| `ativo` | `S`/`N` | |
| `compra_venda` | applies to | `A` Ambas, `C` Entrada, `V` Saída; REQ |
| `ind_pag` | `1` A prazo, `0` À vista, `2` Outras | REQ |
| `n_parcelas` | number of installments | REQ |
| `com_entrada` | with down payment | `S`/`N`; REQ |
| `tipo` | schedule | `M` Mensal, `T` 30 em 30 dias, `P` Personalizado; REQ |
| `dia_fixo`, `periodicidade`, `vencimento_personalizado` | fixed day; `T` Trimestral `S` Semestral `A` Anual; custom days | |
| `desconto_max` | max discount % | REQ, default `0.00` |
| `baixa_primeira` | settle first installment immediately | `S`/`N` |

## `fn_apagar` — payables (Contas a pagar)
Operations: list / insert / update / delete. The ISP's own bills to suppliers (not end-customer debt).

| Field | Meaning | Values / notes |
|---|---|---|
| `id_fornecedor` | supplier | → `fornecedor`; REQ |
| `data_emissao`, `data_vencimento`, `valor` | REQ | |
| `id_contas` | paying cash/bank account | → `contas`; REQ |
| `id_conta` | expense account | → `planejamento_analitico` (Postman marks REQ) |
| `filial_id` | REQ | |
| `tipo_pagamento` | `Dinheiro`, `Boleto`, `Cheque`, `Cartão`, `Depósito`, `Débito`, `Transferencia`, `Pix`; REQ | |
| `tipo_pix`, `chave_pix`, `codigo_barras`, `id_dado_bancario` | how to pay | tipo_pix `CPF_CNPJ`, `CELULAR`, `EMAIL`, `ALEATORIA`, `COPIA_E_COLA` |
| `previsao` | `N` Competência, `S` Caixa, `M` Manual; REQ | |
| `status` | `A` A pagar, `F` Pago, `P` Parcial, `C` Cancelado | RO |
| `status_auditoria` | `A` Aprovado, `R` Reprovado, `C` Corrigido, `N` Não auditado | |
| `liberado` | must be `S` | |
| `valor_aberto`, `valor_pago`, `valor_total_pago`, `data_pagamento`, `valor_cancelado`, `data_cancelamento`, `id_mot_cancelamento` | RO | |
| `id_entrada` | purchase | → `entrada` |
| `eh_despesa_veiculo`, `id_despesa_veiculo` | vehicle expense | |
| centro de custo fields | `centro_custo_regra_criterio` `CE` Centro de custos / `CR` Critério de rateio | |

## `fn_apagar_arquivos` — payable attachments (Arquivos)
List by `fn_apagar_arquivos.id_apagar` (Postman omits the `listar` header; add it). Insert = multipart form-data
`arquivo`, `id_apagar`, `descricao`. `DELETE /fn_apagar_arquivos/<id_arquivo>`. Download: see [financial actions](financial-actions.md).

## `fn_movim_finan` — accounting entries (Lançamentos contábeis)
Operations: list / insert / update / delete. Every receipt, payment, transfer and manual entry is a movement.

| Field | Meaning | Values |
|---|---|---|
| `id_conta` | analytical account | → `planejamento_analitico`; REQ (Postman example uses a cash account id) |
| `data` | date | REQ |
| `debito` / `credito` | amounts | |
| `historico` | description | REQ |
| `tipo_lanc` | entry type | default `M` (manual); examples use `C` credit, `D` debit, `P` payment |
| `id_movim_finan` | parent movement | |
| `id_entrada` / `id_saida` | purchase / sale | |
| `filial_id` | REQ in catalog | |
| `registrado_por`, `atualizado_por` | users | RO |

`fn_movim_finan_credito` (Lançamentos a crédito) and `fn_movim_finan_debito` (Lançamentos a débito): same entity
filtered by side; list with `qtype` on `fn_movim_finan.*`; insert REQ `id_conta`, `data`, `historico` plus `credito`
(`tipo_lanc: "C"`) or `debito` (`tipo_lanc: "D"`), optional `id_movim_finan`, `documento`. Update/delete
`/<table>/<id>`. **Writes change account balances.**

## Planning / chart of accounts
| Table | Purpose (UI) | Key fields |
|---|---|---|
| `planejamento` | synthetic account (Planejamento gerencial / Conta contábil sintética) | `planejamento` REQ name; `tipo` REQ `A` Ativo, `P` Passivo, `R` Receitas, `D` Despesas, `C` Custo, `PT` Patrimônio; `subtipo` `CF` Custo fixo, `CV` Custo variável, `DF` Despesa fixa, `DV` Despesa variável, `DA` Depreciação/amortização; `nivel_superior` → `planejamento`; `cod_planejamento` |
| `planejamento_analitico` | analytical account (Planejamento gerencial analítico) — the `id_conta` of titles and entries | `id_planejamento` REQ → `planejamento`; `planejamento_analitico` REQ name; `ativo` REQ `S`/`N`; `previsao` `M` Manual, `S` Caixa, `N` Competência; `id_planejamento_analitico_finan` → class |
| `planejamento_analitico_finan` | financial class (Classe financeira analítica gerencial) — `id_conta_class_finan*` | `id_planejamento_finan` REQ; `planejamento_analitico` REQ name |

All three: list / insert / update / delete. Structural config; do not change without the ISP's accountant.

## `fn_feriados` — holidays (Feriados)
List / insert / update / delete. Fields: `descricao`, `data` (both REQ), `id_filial` → `filial`. Affects due-date
shifting and interest calculation.

## `cnf_classificacao_tributaria` — tax classification (Classificação tributária)
List / insert / update / delete. Tax rules applied to products/plans on invoice (NF) generation.

| Field | Meaning | Values |
|---|---|---|
| `descricao` | REQ | |
| `tipo_operacao` | `E` Entrada, `S` Saída | |
| `cf_tipo_tributacao` | `ICMS`, `ISSQN`, `NT` Não tributado | REQ |
| `cf_cfop`, `cf_cfop_f` | CFOP → `cnf_cfop`; `cf_ncm` → `produtos_ncm` | |
| `codigo_classificacao_sped` | SPED item class (e.g. `0101` telefonia, `0102` comunicação de dados, `0103` TV) | |
| `icms_regime` | `1` Simples Nacional, `2` Tributação Normal | |
| `icms_sn_stributaria`, `icms_sn_origem`, `modBC`, `cf_aliquota_icms`, … | ICMS | |
| `pis_*`, `cofins_*`, `cf_ipi_*`, `iss_*`, `irrf_*`, `csll_aliquota`, `p_fust`, `p_funttel` | other taxes | insert REQ: `descontar_icms_base_calculo`, `descontar_icms_base_calculo_cofins` (`S`/`N`), `irrf_tipo_retencao` (example `CX`) |

Fiscal config: never edit from an agent unless the ISP's accountant asked.

---

[Receivables and settlements](financial-receivables.md) · [Financial actions](financial-actions.md) · [Billing workflows](financial-recipes.md)
