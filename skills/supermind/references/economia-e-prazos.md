# Caixa, tempo e capacidade

Para patrocínio, parceria ou despesa em nome da entidade, aplique [caixa até o repasse, alçada e impedimentos](compromissos.md) antes de assumir o compromisso.

## Datas que tornam a recomendação executável

Encontre a primeira obrigação que pode falhar e conte de trás para frente. Distinguir a data do relato da data em que o arquivo foi criado evita interpretar uma sexta-feira fictícia como a de hoje. Se o ano, o fuso ou o marco estiverem ambíguos, confirme ou use referências inequívocas como “até dois dias antes do vencimento informado”. Não fixe um calendário absoluto inventado.

1. Anote o primeiro compromisso irreversível, a data de vencimento, o primeiro recebimento utilizável e a data em que cada informação ficará disponível. Distingua aceite, assinatura, início, entrega, competência e pagamento.
2. A apuração precisa terminar antes da decisão que a utiliza. A revisão precisa ocorrer a tempo de interromper ou renegociar. Se não couber, use o que já está disponível para uma medida limitada agora. Proponha extensão de prazo ou proteção provisória. Não use “hoje” para um resultado que só será apurado amanhã.
3. Nomeie responsável, dependência, alçada e alternativa se não houver resposta. Confirme que a transferência não exige acesso ainda não concedido. Ao recomendar suspensão, diga o que ela protege, o que continua funcionando e o que permite reabrir.

## Conta que muda uma escolha

- Compare a mesma unidade, moeda, janela e população. Declare se a margem é de contribuição, operacional ou líquida e como remunera quem trabalha. Separe caixa livre e restrito, receita própria e repasses de terceiros, contratos assinados e dinheiro recebido. Consumo líquido já considera entradas. Não desconte a receita de novo.
- Resultado incremental por período = diferença de contribuição após custos variáveis menos custo fixo adicional, custos de transição e valor das oportunidades sacrificadas ainda não contado. Só desconte custos que de fato cessarem, na data em que cessarem. Evite duplicar folha e custo de oportunidade. Mostre separadamente a projeção de caixa por vencimento.
- Inclua o custo do trabalho hoje invisível, a cobertura de quem assumir tarefas e as horas para ensinar. Se o objetivo for recuperar tempo ou reduzir risco, explicite quantas horas ou qual proteção justificam abrir mão de resultado. O melhor cenário comercial pode não caber na agenda.
- Um ganho de receita de R$ 10 mil por mês com custo recorrente de R$ 15 mil gera um déficit de pelo menos R$ 5 mil por mês se não houver outra economia, mesmo após o teste. Não divida gasto acumulado pela receita bruta para anunciar recuperação. Verifique cliente a cliente a contribuição acumulada e a continuidade do custo.
- Para projeção mês a mês use pagantes ativos equivalentes efetivamente adicionais frente à referência, em vez do total final multiplicado pelo prazo. Se a cada venda sobram R$ 600 e o custo extra é R$ 3 mil, cinco vendas adicionais por período empatam. Se a contribuição for nula ou negativa, mais volume sozinho não cobre a despesa.
- Inclua cenário sem aporte, recebimento tardio e perda de cliente ou fonte crítica. Prazo até saldo zero só é aproximação sob consumo estável. Calcule a primeira quebra da reserva e confira vencimentos dentro de cada período. Se já houver ameaça à continuidade, não espere uma análise longa para buscar alternativas.
- Para dados de marketing use [comparação observável](comparacao-observavel.md). Em despesas, diferencie hipótese de corte, autorização, cancelamento efetivo, obrigação de saída e redução de caixa já observada. Ao escrever para terceiros, preserve essas distinções.

## Capacidade em serviço

Compare volume, duração, simultaneidade e cobertura mínima em cada janela. Um fornecedor pode remover 80 de 100 tarefas e deixar as 20 mais longas. Conte também espera, supervisão, refações, exceções, picos, pausas, obrigações contratuais e indisponibilidade de substitutos. Simule a escala antes de cortar pessoas. Nem toda hora liberada se converte em caixa. Uma vaga pode continuar necessária para cobrir um pico.

## Calculadora local opcional

Com Python 3, execute `python3 scripts/decisao.py MODO` a partir da pasta da skill. Forneça JSON pela entrada padrão, sem dados pessoais. Não precisa de rede nem instalação adicional. Use somente o modo necessário. Os números decimais podem ser strings com ponto. Saídas monetárias são strings decimais. Os três exemplos são fictícios.

- `comparacao` recebe `{"nova":[30,200],"referencia":[10,100]}`. Cada par é contagem de eventos em unidades distintas e total de unidades, nessa ordem. Retorna taxas, pontos percentuais e diferença de contagens reescalada. Não testa causalidade ou significância.
- `recorrencia` recebe `{"ganho_mensal":10000,"custo_mensal":15000,"implantacao":45000,"meses":6}`. Informe ganho de contribuição, já líquido dos custos variáveis e da alternativa, sem contar o novo custo fixo. Fluxo constante desde o mês 1. A recuperação só existe com saldo positivo quando há investimento inicial. Não use em crescimento progressivo.
- `caixa` recebe `{"saldo":9000,"reserva":3000,"apuracao":"2027-01-02","revisao":"2027-01-03","movimentos":[["2027-01-04",-7000],["2027-01-05",8500]]}`. Um fluxo por linha, data ISO e valor com sinal. Em empate de data, os débitos saem primeiro por prudência. Aponte se a revisão é tardia ou as evidências chegarão depois. Só inclua entradas livres e repita sem as incertas. O cálculo não conhece prazos bancários ou feriados.

No modo `caixa`, inclua só entradas utilizáveis para as despesas da simulação. A abertura precede todos os movimentos. O programa ordena débitos antes de créditos na mesma data. O resultado `falta_maxima` é o maior valor necessário para restaurar o piso, inclusive na abertura. Use um cenário separado para o atraso. O cálculo não comprova disponibilidade, mandato nem aprovação. Sem execução de Python, faça a mesma conta por vencimento e informe as premissas.

## Assinaturas e picos de atendimento

Teste adesão voluntária com pessoas de diferentes perfis, incluindo as que ainda não demonstraram entusiasmo. Registre convites, adesões pagas e desistências. Meça horas por assinante e por janela, inclusive custo de espera, distribuição de uso e concentração nos maiores consumidores. Confronte o pico com a capacidade remanescente. Se a margem média for positiva e o serviço falhar para os atuais, limite o piloto e reveja o escopo. Só amplie quando aceitação e cobertura forem sustentáveis juntas.
