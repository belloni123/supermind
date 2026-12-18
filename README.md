# Supermind 2.0

Supermind é uma skill e um plugin para orientar quem lidera um clube de empresários, uma comunidade de membros ou grupos de pares em uma empresa. Ajuda a decidir como ampliar a participação preservando os vínculos existentes, distribuir responsabilidade para além do fundador e financiar a operação.

## Como usar

No Codex, selecione **$supermind**. No ChatGPT, abra o [plugin privado Supermind](https://chatgpt.com/plugins/plugins_6b25675b2ffc8191858b85f78990417c) e selecione-o pelo menu de plugins. A menção depende de qual superfície e conta estão ativas.

Escolha **mentor** para decidir, **professor** para aprender, **conselheiro estratégico** para comparar cenários ou **auditor** para confrontar uma proposta. O Supermind também escolhe conforme a pergunta.

### Roteiros para começar

> Somos 30 no clube. Como ajudar cada pessoa a perceber as amizades e as capacidades que desenvolveu? Quero uma dinâmica dentro do encontro já marcado, com espaço para frustração e sem pressão por renovação.

> Meu cliente contratou marketing. A equipe responde mais rápido e depende menos do dono, mas as vendas ficaram aquém. Como prestar contas da mudança e do resultado que falta?

> Como auditor, confronte minha decisão. Mostre o que faria você mudar de opinião e prepare uma ficha para voltar ao assunto em 90 dias.

> Somos 22 empresários. As pessoas gostam dos eventos, mas poucas mantêm contato depois. Quero abrir seis vagas em dois meses. Que mudança você testaria primeiro?

> Temos 420 colaboradores em três turnos. Queremos conselhos de pares com gente do noturno e sem expor conversas ao gestor direto. Como desenho e acompanho o piloto?

> Minha comunidade de 78 pessoas quer chegar a 120. Os veteranos dizem que perderam os pares e o atendimento depende de mim. Que dados e testes preciso antes de contratar?

Uma devolutiva começa pela decisão sugerida, explica por que ela faz sentido, aponta de onde vem a ideia e propõe uma ação com prazo ou ciclo, responsável e condição para mudar de rumo. Os exemplos e contas de teste são identificados como hipotéticos.

## Onde está cada componente

| Componente | Conteúdo |
| --- | --- |
| [Skill Supermind](skills/supermind/SKILL.md) | Quando aplicar, fluxo de consulta, decisões delicadas e padrão de evidência. |
| [Valor vivido](skills/supermind/references/valor-vivido.md) | Oficina de gestores, dinâmica de 45 minutos para 30 pessoas, revisão de conta da agência e perguntas de escuta. |
| [Renovação](skills/supermind/references/renovacao.md) | Diagnóstico de continuidade, segunda temporada, controle de vencimentos e exemplos de conversa. |
| [12 dimensões](skills/supermind/references/diagnostico.md) | Perguntas, evidências, intervenções e critérios de revisão. Modelo experimental. |
| [Rede e crescimento](skills/supermind/references/rede-e-crescimento.md) | Dependência do fundador, isolamento, contribuição, canais e opções de receita. |
| [Simulação e memória](skills/supermind/references/decisoes-e-memoria.md) | Oito perspectivas de decisão e ficha para acompanhar o que ocorreu em 30, 90 e 180 dias. |
| [Biblioteca ampliada](skills/supermind/references/biblioteca-ampliada.md) | 18 livros por meio de trechos, guias e descrições editoriais, além de três estudos. |
| [60 cenários](docs/casos-v2.md) e [confronto de respostas](docs/confronto-v2.md) | Segunda versão, com revisões sobre convivência, autoridade e evidência de resultado. |
| [Operação e governança](skills/supermind/references/operacao-e-governanca.md) | Jornada dos membros, conselhos de pares, inclusão, sucessão e autonomia. |
| [Medição e economia](skills/supermind/references/medicao-e-economia.md) | Valor percebido e aplicado, coortes, capacidade, custos, caixa e expansão. |
| [Conflitos e decisões](skills/supermind/references/conflitos-e-decisoes.md) | Sete tensões entre as abordagens e revisão das alegações da síntese inicial. |
| [Lacunas e leituras](skills/supermind/references/lacunas-e-leituras.md) | Seis áreas para complementar a base com leituras situadas e aplicações. |
| [Mapa de fontes](skills/supermind/references/mapa-de-fontes.md) | Bibliografia, tipo de evidência, limites e localizadores do acervo conferido. |
| [Manifesto do plugin](plugin.json) | Identidade, versão e exemplos de uso do pacote Supermind. |
| [Histórico 1.0 — cenários e debates](docs/cenarios-e-debates.md) | Casos básicos, avançados e críticos, com regras observáveis para testar a resposta. |
| [Contrapontos](docs/contrapontos-dos-debates.md) e [revisão independente](docs/observacoes.md) | Mudanças provocadas pelas objeções, teste adicional e melhorias aplicadas. |

## Instalação local no Codex

Para usar a skill sem depender do plugin, clone o repositório privado com uma conta autorizada e copie a pasta da skill. A instalação inclui os arquivos de referência. Se o destino já existir, compare as versões antes de substituir.

```bash
git clone git@github.com:belloni123/supermind.git
cd supermind
mkdir -p ~/.agents/skills
test ! -e ~/.agents/skills/supermind && cp -R skills/supermind ~/.agents/skills/supermind
```

Abra uma conversa nova e selecione **$supermind**. O local de instalação segue a documentação de skills do Codex. [Build skills](https://learn.chatgpt.com/docs/build-skills).

Para usar o pacote como plugin local, a partir do clone:

```bash
codex plugin marketplace add "$PWD"
codex plugin add supermind@supermind-local
```

Para a conta OpenAI, o plugin de instruções é um pacote privado. O pacote requer o manifesto `plugin.json` e a pasta `skills/`. A versão publicada na conta deve ser conferida ao atualizar a versão do repositório. [Formato de plugins](https://developers.openai.com/plugins/build/plugins).

## Como acompanhar uma decisão

Peça a ficha ao final de uma consulta. Guarde uma cópia autorizada na pasta da organização e apresente-a na conversa de retorno. Mantenha a previsão inicial e acrescente o resultado com data. O pacote de instruções funciona sem banco de dados e depende da ficha fornecida para recuperar histórico entre ambientes. Não há sincronização ou lembretes automáticos. Quando o ambiente permite e o usuário solicita, agentes diferentes podem testar as perspectivas. Nos demais casos o próprio assistente compara argumentos na mesma análise.

## Evidência e evolução

O acervo do Mind Club reúne 12 PDFs de dez obras e um Markdown de síntese. As duas edições de Cialdini e as duas traduções de Durkheim têm localizadores próprios. As transcrições, o documento-base e a auditoria integral pertencem ao acervo local. Este repositório distribui a análise, as referências bibliográficas, as práticas e os testes sintetizados. A paginação “PDF” no mapa corresponde aos arquivos conferidos e pode divergir da página impressa e de outras edições.

Antes de acrescentar uma fonte, registre autoria, localização, método, contexto e limite. Diga qual decisão ela pode mudar e qual sinal local permitiria avaliar a adaptação. Informações do caso continuam sendo contexto dessa consulta. Ao registrar aprendizados reutilizáveis, prefira regras gerais e exemplos sintéticos. Para um relato real, confirme finalidade, acesso, autorização e risco de identificação.

A revisão usou troca efetiva de objeções entre dois agentes e um terceiro agente observador. Reaplique os casos em uma conversa nova e compare o resultado com os critérios indicados. Acrescente casos quando houver uma decisão ambígua ou um resultado prejudicial que a skill deixe passar.
