# Supermind 2.1.1

Supermind é uma skill e um plugin para orientar quem lidera um clube de empresários, uma comunidade de membros ou grupos de pares em uma empresa. Ajuda a decidir como ampliar a participação preservando os vínculos existentes, distribuir responsabilidade para além do fundador e financiar a operação.

[Leia a história pública das 100 perguntas](https://supermind-debate.vercel.app) · [Confira a versão 2.1.1](docs/validacao-2.1.1.md) · [Abra a skill](skills/supermind/SKILL.md)

## Instalar no ChatGPT

[Baixar Supermind 2.1.1 para o ChatGPT](https://github.com/belloni123/supermind/releases/download/v2.1.1/supermind-2.1.1.zip)

1. Mantenha o ZIP compactado. Use o arquivo do link acima. O ZIP de código-fonte do GitHub tem outra estrutura.
2. Abra o ChatGPT na web com sua conta e procure **Plugins → Adicionar arquivo ZIP**. A opção depende da conta e das permissões do espaço.
3. Selecione o ZIP, confirme a importação e abra o Supermind em uma conversa nova. Cada cópia é independente. Para atualizar, importe a nova versão quando disponível.

[Orientações da OpenAI](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)

## Kit para o primeiro encontro

[Abrir roteiro, fichas e painel no mesmo link](https://supermind-debate.vercel.app/#kit) · [Baixar para uso offline](https://supermind-debate.vercel.app/kit/kit-encontro.zip)

Convide outro membro para conduzir os 20 minutos. Imprima um guia para quem conduz e uma folha privada por participante. A gestão recebe somente os canhotos opcionais. Use o painel sem nomes e mantenha a ficha exportada em local privado. A Mentoria Multidisciplinar rc.5 é um piloto independente e não faz parte do download.

## O que a versão 2.1.1 corrigiu

Em seis situações avaliadas por dois agentes sem identificar as versões, o Supermind 2.1.0 atendeu a 22 dos 24 critérios. As duas omissões mudavam o que o gestor podia fazer com a resposta.

- Ao redigir uma recusa, explique na própria mensagem por que um critério prevalece sobre o outro e ofereça um próximo passo possível. Aplique o mesmo cuidado quando alguém pede uma exceção de acesso.
- Ao testar a expansão, inclua o novo público e verifique se o trabalho cabe no tempo de cada facilitador. Defina como lidar com ausências e conferir se houve ajuda concreta sem depender do fundador.
- Ao explorar o valor de uma decisão ainda sem uso, pergunte por evidências pendentes e acolha a possibilidade de o clube ter contribuído pouco ou nada.

A revisão 2.1.1 cumpriu **24 de 24 critérios** na repetição dos mesmos seis casos. Em outros três cenários, dois foram completos e um ficou parcial. No piloto de produção, verificar que uma rotina mudou ainda deixa uma pergunta em aberto. **Que sugestão do colega pesou na decisão, se alguma?** O auditor considerou a lacuna resolvida na resposta ao contraponto, preservando a avaliação parcial da primeira resposta.

[Veja exemplos e o método dos testes](docs/validacao-2.1.1.md) · [Abra a dinâmica de 20 minutos para 30 empresários](https://supermind-debate.vercel.app/#oficina)

## Histórico da versão 2.1.0

**Resultado da versão 2.1.0.** Na última repetição dos dez casos reservados, o auditor verificou as 30 condições e considerou as dez respostas integrais. A [história dos testes](docs/validacao-2.1.md) registra também a rodada que falhou, seus motivos e os limites dessa conclusão.

### O que mudou na 2.1.0

Uma proposta pode proteger a missão do clube e mesmo assim ser impossível de cumprir. Ao orientar sobre parcerias ou despesas, o Supermind agora verifica as duas condições antes de sugerir o aceite.

- **Caixa por vencimento.** Quanto está livre para esta finalidade? Qual reserva precisa permanecer disponível? O que vence antes do primeiro repasse? Se atrasar, em que dia faltará dinheiro e quanto?
- **Poder de decisão.** Quem negocia, aprova, assina e libera o gasto? A autorização cobre o valor total, o prazo e a finalidade? Quem tem vínculo com o parceiro?

Se uma resposta essencial faltar, o mentor pode redigir uma minuta condicional para avançar a negociação. A ressalva deve acompanhar o trecho que será encaminhado. O [exemplo de patrocínio](skills/supermind/references/compromissos.md) mostra o que fazer se faltar dinheiro mesmo com aprovação formal.

A versão conserva os quatro modos e as 12 dimensões de comunidade. Incorpora recursos da primeira candidata de mentoria multidisciplinar para distinguir uma intenção de um fato, rever conselhos anteriores, testar hipóteses e proteger a autonomia de quem recebe a orientação. A calculadora local é opcional. Nenhum dado precisa ser enviado a um serviço adicional para usá-la.

### O que o segundo debate acrescentou

Em 30 casos avaliados sem identificar a origem das respostas, o modelo sozinho, o Supermind 2.0 e a candidata independente rc.2 empataram em 88 de 90 pontos. A versão 2.1 não participou desse confronto. O resultado orientou ajustes em quatro situações.

| Quando há... | O que o gestor precisa receber |
| --- | --- |
| Nova assinatura de serviço | Critérios para medir uso por cliente, pico e concentração antes de crescer. |
| Impasse entre colegas | Pergunta sobre o custo de esperar, prazo e pessoa responsável pelo desempate. |
| Mais interessados que vagas | Seleção verificável, comunicação do resultado e próxima oportunidade. |
| Exceção de preço ou alçada | Caminho para encontrar quem aprova a exceção sem centralizar o trabalho rotineiro. |

Na reaplicação dirigida desses temas com a 2.1, outro agente conferiu 15 condições em cinco respostas e considerou todas atendidas. Os cinco casos foram selecionados após a comparação. Ainda não há evidência de superioridade geral ou de aumento de retenção em campo.

O reteste também mostrou um risco em comparações de custos. Quando há promessa de gratuidade, a skill orienta conferir a regra técnica de cobrança, o saldo de franquia e os excedentes. Veja [fontes e limites](skills/supermind/references/fontes-e-limites.md).

## Como usar

No Codex, selecione **$supermind**. No ChatGPT, selecione a cópia que você importou pelo menu de plugins.

Escolha **mentor** para decidir, **professor** para aprender, **conselheiro estratégico** para comparar cenários ou **auditor** para confrontar uma proposta. O Supermind também escolhe conforme a pergunta.

### Roteiros para começar

> A empresa vai pagar depois da abertura da turma e pediu um “de acordo” hoje. O diretor comercial pode responder? Mostre o que verificar, simule um atraso e escreva uma mensagem que possamos encaminhar.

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
| [Compromissos](skills/supermind/references/compromissos.md) e [proteção](skills/supermind/references/protecao-e-autoridade.md) | Verba vinculada, mandato, interesses, privacidade e segurança. |
| [Comparação](skills/supermind/references/comparacao-observavel.md) e [economia](skills/supermind/references/economia-e-prazos.md) | Escolha de piloto, janelas, cálculo incremental e calendário de caixa. |
| [Condução](skills/supermind/references/diagnostico-e-conducao.md), [comunidade](skills/supermind/references/comunidade-e-valor.md) e [revisão](skills/supermind/references/memoria-e-revisao.md) | Diagnóstico, autonomia, devolutiva e registro do que mudou. |
| [Fontes](skills/supermind/references/fontes-e-limites.md) e [leituras críticas](skills/supermind/references/leituras-criticas.md) | Tipos de evidência, limites de acesso e confronto de ideias. |
| [Manifesto do plugin](plugin.json) | Identidade, versão e exemplos de uso do pacote Supermind. |
| [Histórico 1.0 — cenários e debates](docs/cenarios-e-debates.md) | Casos básicos, avançados e críticos, com regras observáveis para testar a resposta. |
| [Contrapontos](docs/contrapontos-dos-debates.md) e [revisão independente](docs/observacoes.md) | Mudanças provocadas pelas objeções, teste adicional e melhorias aplicadas. |

## Versões e material para compartilhar

O [repositório público](https://github.com/belloni123/supermind) reúne a versão 2.1.1, a documentação e os testes. Para consultar a linha de base, abra o [Supermind 2.0 original](https://github.com/belloni123/supermind/tree/5d5a1915eb3ae4705d54b26ffee2521c1cad8b2c). A comparação de três ambientes continua separada. O [Supermind 2.1.0](https://github.com/belloni123/supermind/tree/5788b9e5656fe7fc3f0c9e74bcb9fdf720ec601c) continua acessível. As candidatas rc.2 a rc.4 seguem como material de pesquisa.

Para compartilhar o material de encontro, envie o [caderno público do debate](https://supermind-debate.vercel.app). Ele traz dez casos recontados, dinâmicas de 20 e 60 minutos para 30 empresários e uma simulação de caixa. A oficina de 45 minutos da skill é uma alternativa para encontros mais curtos. O site estático está em [site/](site/index.html) e pode ser testado no computador com `python3 -m http.server --bind 127.0.0.1 --directory site 8080`. Publique apenas a pasta `site/`.

## Instalação local no Codex

Para usar a skill sem depender do plugin, clone o repositório público e copie a pasta da skill. A instalação inclui os arquivos de referência. Se o destino já existir, compare as versões antes de substituir.

```bash
git clone https://github.com/belloni123/supermind.git
cd supermind
mkdir -p ~/.agents/skills
test ! -e ~/.agents/skills/supermind && cp -R skills/supermind ~/.agents/skills/supermind
```

Abra uma conversa nova e selecione **$supermind**. O local de instalação segue a documentação de skills do Codex. [Build skills](https://learn.chatgpt.com/docs/build-skills).

Para usar o pacote como plugin local, a partir do clone, use os comandos abaixo se ainda não houver outro marketplace com o mesmo nome. Confira a origem registrada antes de alterar uma instalação existente.

```bash
codex plugin marketplace add "$PWD"
codex plugin add supermind@supermind-local
codex plugin list --marketplace supermind-local --json
```

Para a conta OpenAI, o plugin de instruções é um pacote privado. O pacote requer o manifesto `plugin.json` e a pasta `skills/`. A versão publicada na conta deve ser conferida ao atualizar a versão do repositório. [Formato de plugins](https://developers.openai.com/plugins/build/plugins).

## Como acompanhar uma decisão

Peça a ficha ao final de uma consulta. Guarde uma cópia autorizada na pasta da organização e apresente-a na conversa de retorno. Mantenha a previsão inicial e acrescente o resultado com data. O pacote de instruções funciona sem banco de dados e depende da ficha fornecida para recuperar histórico entre ambientes. Não há sincronização ou lembretes automáticos. Quando o ambiente permite e o usuário solicita, agentes diferentes podem testar as perspectivas. Nos demais casos o próprio assistente compara argumentos na mesma análise.

## Evidência e evolução

O acervo do Mind Club reúne 12 PDFs de dez obras e um Markdown de síntese. As duas edições de Cialdini e as duas traduções de Durkheim têm localizadores próprios. As transcrições, o documento-base e a auditoria integral pertencem ao acervo local. Este repositório distribui a análise, as referências bibliográficas, as práticas e os testes sintetizados. A paginação “PDF” no mapa corresponde aos arquivos conferidos e pode divergir da página impressa e de outras edições.

Antes de acrescentar uma fonte, registre autoria, localização, método, contexto e limite. Diga qual decisão ela pode mudar e qual sinal local permitiria avaliar a adaptação. Informações do caso continuam sendo contexto dessa consulta. Ao registrar aprendizados reutilizáveis, prefira regras gerais e exemplos sintéticos. Para um relato real, confirme finalidade, acesso, autorização e risco de identificação.

Na revisão inicial da 2.0, dois agentes trocaram objeções e um terceiro registrou observações. A [avaliação posterior](docs/validacao-2.1.md) separa o estudo de 100 interações, a pesquisa paralela e os testes da versão 2.1. Reaplique os casos em uma conversa nova e compare o resultado com os critérios indicados. Acrescente casos quando houver uma decisão ambígua ou um resultado prejudicial que a skill deixe passar.
