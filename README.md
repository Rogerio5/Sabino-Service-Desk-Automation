# Sabino Service Desk Automation

**Sabino.AI — Central de Atendimento | Low-Code/No-Code**

[English summary](README.en.md) · [Evidências](EVIDENCE.md) · [Roadmap](ROADMAP.md)

Projeto educacional de Rogério Augusto Sabino, desenvolvido em 2026, no contexto da formação AWS re/Start — Escola da Nuvem (vínculo informado pelo autor).

> Status: documentação recuperada com evidências visuais de Tally, Airtable e Activepieces; exportação e histórico detalhado do fluxo ainda pendentes. Este repositório não contém um ambiente implantado nem um workflow importável.

## Problema e solução

Uma solicitação de atendimento precisa ser recebida, registrada e confirmada ao solicitante. O fluxo documentado integra quatro plataformas para automatizar essas tarefas.

```mermaid
flowchart LR
    U[Solicitante] --> T[Tally]
    T --> A[Activepieces]
    A --> B[Airtable]
    B -->|Registro concluído| G[Gmail via Activepieces]
    G -->|Confirmação| U
```

O diagrama representa a sequência lógica recuperada, não uma exportação da configuração original. Activepieces orquestra as ações; Airtable não envia o e-mail diretamente.

| Ferramenta | Finalidade |
|---|---|
| Tally | Captura da solicitação |
| Activepieces | Integração e execução do fluxo |
| Airtable | Registro dos chamados |
| Gmail | Confirmação automática |

## Acesso às plataformas

| Plataforma | Acesso oficial | Componente do projeto |
|---|---|---|
| Tally | [tally.so](https://tally.so/) | Sabino.AI — Central de Atendimento |
| Airtable | [airtable.com](https://airtable.com/) | Tabela Chamados |
| Activepieces | [activepieces.com](https://www.activepieces.com/) | Sabino.AI — Automação de Atendimento |

Os endereços acima levam às plataformas oficiais. O acesso aos ambientes originais depende de autenticação e permissões. Os links específicos do formulário, da base e do fluxo ainda não foram recuperados; nenhuma permissão de compartilhamento foi alterada.

## Resultado histórico

Um currículo de outubro de 2026 registra que o fluxo foi publicado e testado de ponta a ponta, com três etapas concluídas. A declaração é histórica e não foi reproduzida nesta revisão. Foram recuperadas capturas das três plataformas em 18/12/2026. Elas mostram duas submissões completas no Tally, registros correspondentes no Airtable e a versão #1 do workflow no Activepieces. Logs, exportação, tempos e confirmação de entrega por Gmail ainda não foram recuperados.

## Funcionalidades e estado

| Item | Estado |
|---|---|
| Formulário de abertura com quatro campos obrigatórios | Observado |
| Quatro categorias de atendimento | Observado |
| Registro de chamados com status Aberto | Observado |
| Workflow com três etapas, versão #1 | Observado |
| Entrega de confirmação por Gmail | Ação configurada; recibo não recuperado |
| Controle de SLA, deduplicação e tratamento de falhas | Evoluções propostas |

## Contexto AWS

O projeto está associado à formação AWS re/Start conforme informação do autor. Não há evidência de uso de serviços AWS ou de implantação na AWS neste fluxo. Recursos como Lambda, S3 e DynamoDB não são apresentados como implementados.

## Demonstração visual

Capturas reais recuperadas em 18/12/2026. As imagens foram recortadas ou tiveram dados pessoais ocultados para publicação. Não são simulações de interface.

### 1. Formulário de atendimento — Tally

![Formulário Sabino.AI com campos obrigatórios e categorias de atendimento](evidence-tally-form.png)

### 2. Submissões de teste — Tally

![Duas submissões completas registradas no Tally, com e-mails ocultados](evidence-tally-submissions.png)

### 3. Registro de chamados — Airtable

![Tabela Chamados com registros de teste e respectivos status, com dados pessoais ocultados](evidence-airtable.png)

### 4. Orquestração — Activepieces

![Workflow versão 1: nova submissão Tally, criação de registro Airtable e envio via Gmail](evidence-activepieces.png)

As imagens demonstram a configuração e os registros históricos observados. Não comprovam uma nova execução ponta a ponta nem a entrega do e-mail. Consulte a [documentação das capturas](SCREENSHOTS.md).

## Documentação

- [Arquitetura e limites](ARCHITECTURE.md)
- [Guia de reconstrução](RECONSTRUCTION.md)
- [Plano de validação](TEST-PLAN.md)
- [Segurança e privacidade](SECURITY.md)
- [Roadmap](ROADMAP.md)
- [Evidências e rastreabilidade](EVIDENCE.md)
- [Workflow](WORKFLOW.md)
- [Modelo de formulário e dados](DATA-MODEL.md)
- [Capturas do projeto](SCREENSHOTS.md)

## Verificação da documentação

Execute `python validate_docs.py` na raiz do repositório (Python 3, sem dependências externas). O script valida links locais e o exemplo CSV. Não executa a automação em serviços externos.

## Reprodução

A configuração completa e a exportação original não estão disponíveis. Use o guia para montar um ambiente de teste com suas próprias contas, dados fictícios e caixa de e-mail de teste. Nenhuma credencial está incluída.

## Autor

Rogério Augusto Sabino — [GitHub](https://github.com/Rogerio5)

Revisão documental V1.0 — 18/12/2026. Nenhuma licença de reutilização foi escolhida pelo autor.
