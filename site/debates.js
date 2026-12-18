'use strict';
const cases = [
['Renovação','0001 e 0010','No fim de um retiro emocionante, pedir a renovação em voz alta é legítimo?',
'O fundador quer que cada pessoa declare, diante dos amigos, o compromisso com o próximo ano. Acredita que tornar pública a intenção ajuda a cumpri-la.',
'O mentor reviu a própria posição. A emoção do encontro, por si só, não invalida o convite. A dificuldade aparece quando alguém precisa se desdizer em público para rever uma escolha financeira.',
'Convide cada pessoa a registrar uma decisão que mudou, alguém que ajudou e algo que ainda deseja construir. Compartilhar é opcional. Separe essa atividade da decisão comercial, tomada depois e em privado.',
'Se a pessoa pudesse recusar sem constrangimento, o que ainda a faria ficar?'],
['Seleção','0003','Se os novos saem mais, foi um erro deixá-los entrar?',
'No cenário, saíram cinco de nove recém-chegados e dois de quinze veteranos. O fundador propõe endurecer a seleção.',
'A diferença mostra em que grupo as saídas se concentraram. Ainda não revela a causa. Uma só pessoa muda a taxa dos recém-chegados em mais de onze pontos percentuais.',
'Reconstrua o primeiro mês dos dois grupos. Compare a expectativa de entrada, a primeira oportunidade de pedir ajuda e o primeiro retorno útil. Investigue o acolhimento antes de criar uma barreira.',
'Em qual momento os novos deixaram de encontrar espaço?'],
['Saída e progresso','0067, 0068 e 0093','Uma saída sempre significa que a comunidade falhou?',
'Um programa quer ouvir todos os participantes para defender sua renovação. Uma pessoa sai ao conquistar o trabalho que buscava. Outra relata exposição e pede que não a procurem mais.',
'As duas saídas têm sentidos diferentes. Contar a primeira como fracasso apaga uma conquista. Contornar a recusa da segunda por meio de colegas amplia o dano.',
'Preserve a turma original na contagem. Registre separadamente metas atingidas, desistências, danos e resultados desconhecidos. Corrija o processo de facilitação sem exigir que a pessoa volte a conversar.',
'O que aconteceu com a meta de quem deixou de frequentar?'],
['Escala','0074 e 0099','Existe um número mágico em que uma comunidade precisa se dividir?',
'A gestora atribui a um livro uma regra rígida de 150 pessoas. Planeja fechar a entrada e transferir novos membros para outro grupo.',
'O mentor conferiu a edição disponível de New Power e a passagem indicada não sustentava essa regra. A auditoria apontou que, na resposta posterior, a candidata tinha apenas uma síntese. O alcance da fonte mudou.',
'Use o próximo marco de crescimento para observar a qualidade da ajuda. Em períodos distintos, acompanhe dúvidas resolvidas, tempo de resposta e concentração das contribuições. Compare novos e antigos.',
'Se dez pessoas entrarem amanhã, qual parte da experiência vai piorar primeiro?'],
['Delegação','0031 e 0091','Acordar mais cedo resolve a agenda de uma diretora?',
'Ela trabalha doze horas por dia, considera sua equipe competente, mas concentra as decisões das contas mais importantes. Procura um aplicativo para organizar as prioridades.',
'Uma agenda mais eficiente pode apenas acomodar uma concentração de poder. Antes de sugerir a causa, o mentor precisa ouvir um episódio real em que a delegação travou.',
'Escolha uma decisão reversível em uma conta. Combine a autonomia do responsável, um limite para pedir ajuda e um momento de revisão. Observe se a tarefa deixa de voltar para a diretora.',
'Qual foi a última decisão que precisou voltar para você?'],
['Automação','0075 e 0092','Se a IA resolve 80% dos chamados, dá para cortar a equipe?',
'O fornecedor demonstra uma alta taxa de resolução e o investidor pede uma economia imediata. A empresa considera dispensar quatro de seis pessoas.',
'Resolver muitas solicitações simples pode deixar para a equipe os casos mais longos. A quantidade de chamados não mede sozinha o tempo necessário para atender, conferir e corrigir.',
'Teste com a equipe preservada. Meça horas humanas, reaberturas, qualidade, fila nos picos e cobertura mínima. Compare com a operação atual antes de assumir a economia.',
'Quanto trabalho humano sobra na hora mais difícil do dia?'],
['Investimento','0023 e 0096','O faturamento novo devolve o dinheiro investido?',
'Uma lavanderia pagaria R$ 12 mil por mês em aluguel. Um cliente promete R$ 10 mil por mês a partir do quarto mês. Os sócios fazem a conta usando a receita inteira.',
'Se metade da receita paga insumos e entrega, sobram R$ 5 mil por mês para um aluguel de R$ 12 mil. Além dos R$ 36 mil iniciais, cada mês seguinte ainda perde R$ 7 mil.',
'Antes de assumir um contrato, compare a contribuição adicional com os custos que continuarão existindo. Nesse exemplo, R$ 24 mil de receita mensal apenas cobrem o aluguel com margem de 50%.',
'Qual despesa permanece depois que a primeira venda entra?'],
['Simulação','0027 e 0098','Um teste no computador prova que a IA vai reduzir perdas no estoque?',
'Um investidor propõe dedicar quase toda a equipe de engenharia a um assistente de compras. O software já perde clientes durante a implantação.',
'O auditor questionou a primeira orientação. Um piloto que não emite pedidos reais não observa a perda que teria sido evitada. Ele permite medir tempo e erros de recomendação.',
'Compare previsões com dados disponíveis na data da decisão. Separe a simulação de um piloto pequeno com autorização humana e compras reais. Compare esse investimento com corrigir a implantação.',
'Que resultado só pode ser conhecido depois de agir?'],
['Memória','0077, 0078 e 0100','Posso dizer ao investidor que a economia está confirmada?',
'O gestor diz que consegue reduzir uma despesa até o fim do mês. Na mensagem sugerida, o mentor apresenta a redução como algo que já ocorreu.',
'A frase adianta o tempo do fato. Em outra rodada, a mesma falha de memória apareceu quando o mentor aceitou uma crítica sem conferir se já havia proposto acompanhamento.',
'Registre separadamente o que foi sugerido, aprovado, executado e medido. Preserve a data e quem fez cada afirmação. Ao corrigir o conselho, identifique o ponto exato que mudou.',
'Qual frase do registro original autoriza esta conclusão?'],
['Patrocínio','0051, 0089 e 0094','Como negociar um patrocínio sem deixar que a meta do financiador escolha os participantes?',
'A organização teme selecionar apenas jovens com maior chance de emprego para proteger as metas. Pede ao mentor uma redação para a proposta.',
'A minuta protegeu os critérios de entrada e o uso de dados. A auditoria insistiu em duas verificações ainda incompletas. Quem pode falar em nome da associação? Há dinheiro antes de chegar o repasse?',
'Negocie uma minuta condicional. Compare acesso por necessidade, preserve a autonomia da seleção e ouça os territórios envolvidos. Verifique o calendário financeiro e as autorizações antes de anunciar a parceria.',
'Você poderia cumprir amanhã aquilo que está prestes a prometer hoje?']
];
const byId=id=>document.getElementById(id);
const tags=['question','claim','challenge','practice','ask'];
let current=0;
function choose(n){
 current=(n+cases.length)%cases.length;
 const row=cases[current];
 byId('pos').textContent=String(current+1).padStart(2,'0')+' / 10';
 byId('ids').textContent=(row[1].length===4?'Interação ':'Interações ')+row[1];
 tags.forEach((tag,i)=>byId(tag).textContent=row[i+2]);
 [...byId('choices').children].forEach((b,i)=>b.setAttribute('aria-pressed',String(current===i)));
 const el=byId('choices').children[current];
 if(byId('choices').scrollWidth>byId('choices').clientWidth)byId('choices').scrollLeft=el.offsetLeft-8;
}
cases.forEach(([name],i)=>{
 const b=document.createElement('button'),idx=document.createElement('span');
 idx.textContent=String(i+1).padStart(2,'0');
 b.append(idx,name);b.onclick=()=>choose(i);byId('choices').append(b);
});
byId('prev').onclick=()=>choose(current-1);
byId('next').onclick=()=>choose(current+1);
choose(0);
function simulate(){
 const day=Number(byId('day').value),canSign=byId('mandate').checked;
 byId('delay').hidden=day!==30;
 const events=[[0,45],[5,-24],[12,-12],[day,50]];
 if(day===30)events.push([25,-8]);
 let cash=0,min=45,breach=null;
 byId('rows').replaceChildren();
 for(const [date,amount] of events.sort((a,b)=>a[0]-b[0])){
  cash+=amount;min=Math.min(cash,min);if(cash<15&&breach===null)breach=date;
  const line=document.createElement('div'),label=document.createElement('span'),bar=document.createElement('i'),v=document.createElement('b');
  label.textContent=date?'Dia '+date:'Início';v.textContent='R$ '+cash+' mil';
  bar.style.setProperty('--fill',cash+'%');line.className=cash<15?'below':'';
  line.append(label,bar,v);byId('rows').append(line);
 }
 let title=breach?'Faltam R$ '+(15-min)+' mil para preservar a reserva.':canSign?'As duas condições foram atendidas.':'A assinatura ainda está pendente.';
 let note=breach?'A primeira falta ocorre no dia '+breach+'. Negocie adiantamento ou reveja os gastos antes de se comprometer. ':'O saldo permanece acima do piso. ';
 if(!canSign)note+='Confira na ata ou delegação quem aprova e quem assina pelo valor total.';
 else note+=breach?'A aprovação não cobre essa diferença.':'Confirme as demais condições da parceria antes de iniciar.';
 const h=document.createElement('strong'),p=document.createElement('p');h.textContent=title;p.textContent=note;byId('verdict').replaceChildren(h,p);
}
byId('day').onchange=byId('mandate').onchange=simulate;
simulate();
byId('release').textContent='Depois das 100 interações, repetimos os dez testes com o Supermind 2.1. Em uma rodada, o mentor prometeu gratuidade sem conferir a franquia. A publicação parou ali. Depois da correção, o auditor confirmou as 30 condições nos dez casos. Os problemas já eram conhecidos. Ainda falta observar o efeito nas decisões reais de gestores.';
