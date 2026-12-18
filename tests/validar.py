"""Valida o pacote Supermind e os cálculos locais. Python 3.10+ com PyYAML."""
import json
import re
import subprocess
import sys
from decimal import Decimal
from pathlib import Path
import yaml

skill = 'skills/supermind'
def check(root):
    s = root/skill
    manifest=json.loads((root/'plugin.json').read_text())
    assert manifest['name']=='supermind' and manifest['version']=='2.1.1'
    assert manifest['$schema']=='https://agent-plugins.org/schemas/1.0.0/plugin.schema.json'
    body = (s/'SKILL.md').read_text()
    y = yaml.safe_load(body.split('---')[1])
    assert y['name']==s.name and y['metadata']['version']==manifest['version']
    meta=yaml.safe_load((s/'agents/openai.yaml').read_text())
    assert '$'+s.name in meta['interface']['default_prompt']
    seen=set()
    count=0
    for doc in s.rglob('*.md'):
        if doc.name.startswith('._'):continue
        content=doc.read_text()
        assert not any(item in content for item in ('/Volumes/', '/Users/', '.experimento-mentoria', 'TODO', 'FIXME'))
        for dest in re.findall(r'\]\(([^)]+)\)',content):
            if dest.startswith('https://'):continue
            anchor=dest.partition("#")[2]
            dest=(doc.parent/dest.split("#",1)[0]).resolve() if not dest.startswith("#") else doc.resolve()
            if anchor:
                headers=re.findall(r'^#+ (.*)$',dest.read_text(),flags=re.M)
                slugs=[re.sub(r'[^\w -]','',x.lower()).replace(' ','-') for x in headers]
                assert anchor in slugs, (doc,dest,anchor)
            assert dest.is_relative_to(s.resolve()) and dest.is_file(),(doc,dest)
            count+=1
            if doc.name=='SKILL.md':seen.add(dest)
    assert seen=={p.resolve() for p in (s/'references').glob('*.md') if not p.name.startswith('._')}
    def run(mode,payload,fail=False):
        raw=payload if isinstance(payload,str) else json.dumps(payload)
        p=subprocess.run([sys.executable,'-B',str(s/'scripts/decisao.py'),mode],
                       capture_output=True,text=True,input=raw,cwd=root)
        if fail:
            assert p.returncode==2 and 'Traceback' not in p.stderr, (mode,p)
            return
        assert p.returncode==0, p.stderr
        return json.loads(p.stdout)
    a=run('comparacao',dict(nova=[30,200],referencia=[10,100]))
    assert Decimal(a['diferenca_pp'])==5 and Decimal(a['contraste_reescalado'])==10
    assert Decimal(run('comparacao',dict(nova=[1,3],referencia=[2,6]))['contraste_reescalado'])==0
    assert Decimal(run('comparacao',dict(nova=[0,10],referencia=[8,10]))['diferenca_pp'])==-80
    r=dict(ganho_mensal=10000,custo_mensal=15000,implantacao=45000,meses=6)
    b=run('recorrencia',r)
    assert b['deficit_recorrente'] and b['meses_recuperacao'] is None and Decimal(b['acumulado'])==-75000
    assert run('recorrencia',dict(r,ganho_mensal=15000))['meses_recuperacao'] is None
    assert run('recorrencia',dict(r,ganho_mensal=25000))['meses_recuperacao']==5
    assert run('recorrencia',dict(r,implantacao=0))['meses_recuperacao']==0
    assert run('recorrencia',dict(r,implantacao='0.30',ganho_mensal='15000.1'))['meses_recuperacao']==3
    cash=dict(saldo=9000,reserva=3000,apuracao='2027-01-02',revisao='2027-01-03',
              movimentos=[['2027-01-05',8500],['2027-01-04',-7000]])
    v=run('caixa',cash)
    assert v['primeira_quebra']=='2027-01-04' and v['saldo_final']=='10500' and not v['alertas']
    assert len(run('caixa',dict(cash,revisao='2027-01-05',apuracao='2027-01-06'))['alertas'])==3
    assert run('caixa',dict(cash,saldo=2000))['primeira_quebra']=='saldo inicial'
    assert run('caixa',dict(cash,movimentos=[['2027-01-04',7000],['2027-01-04',-7000]]))['menor_saldo']=='2000'
    assert run('caixa',dict(cash,saldo=10000))['primeira_quebra'] is None
    invalid=[
        ('comparacao',dict(nova=[0,0],referencia=[1,1])),
        ('comparacao',dict(nova=[2,1],referencia=[1,2])),
        ('comparacao',dict(nova=[True,1],referencia=[1,2])),
        ('comparacao',dict(nova=[1.5,4],referencia=[2,4])),
        ('caixa',dict(cash,apuracao='2027-02-30')),
        ('caixa',dict(cash,movimentos=[])),
        ('caixa',dict(cash,reserva=-1)),
        ('recorrencia',dict(r,meses=0)),
        ('recorrencia',dict(r,custo_mensal='NaN')),
        ('recorrencia',dict(r,implantacao=-1)),
        ('caixa','{"saldo":1,"saldo":2}'),
        ('caixa','{')
    ]
    for mode,pay in invalid:run(mode,pay,True)

    # Testar o pior momento do fluxo, não apenas o saldo final.
    lead=dict(cash, saldo=45000, reserva=15000)
    gastos=[['2027-01-05',-24000],['2027-01-12',-12000]]
    casos=[
        (45000, gastos+[['2027-01-20',50000]], 6000, '2027-01-12',59000),
        (45000, gastos+[['2027-01-30',50000],['2027-01-25',-8000]],14000,'2027-01-12',51000),
        (51000, gastos,0,None,15000),
        (45000, gastos+[['2027-01-12',50000]],6000,'2027-01-12',59000),
        (14000,[['2027-01-05',9000]],1000,'saldo inicial',23000),
        (45000,gastos+[['2027-01-04',6000]],0,None,15000),
        ('50999.99',gastos,'0.01','2027-01-12','14999.99'),
        (45000,gastos+[['2027-01-15',30000],['2027-01-18',-41000]],17000,'2027-01-12',-2000),
    ]
    for saldo,movimentos,gap,first,final in casos:
        v=run('caixa',dict(lead,saldo=saldo,movimentos=movimentos))
        assert Decimal(v['falta_maxima'])==Decimal(gap) and v['primeira_quebra']==first
        assert Decimal(v['saldo_final'])==Decimal(final)
    for bad in [True,'Infinity','1e500000',[],None]:
        run('caixa',dict(lead,saldo=bad),True)
    print(f'OK · {len(seen)} módulos · {count} links · {13+len(casos)} cenários de cálculo · {len(invalid)+5} rejeições')
if __name__=='__main__':
    check(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1])
