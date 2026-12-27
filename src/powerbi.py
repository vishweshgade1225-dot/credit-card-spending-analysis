from pathlib import Path
import json,csv
root=Path(__file__).resolve().parents[1]
base=root/'07_Power_BI'
def save(path,obj):
    f=base/path
    f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(json.dumps(obj,indent=2),encoding='utf8')
def schema(name,v='1.0.0'):
    return {'$schema':'https://developer.microsoft.com/json-schemas/fabric/'+('item/'+name).replace('item/../','')+'/'+v+'/schema.json'}
save('Cards.pbip',{**schema('../pbip/pbipProperties'),'version':'1.0','artifacts':[{'report':{'path':'Cards.Report'}}],'settings':{'enableAutoRecovery':True}})
save('Cards.Report/definition.pbir',{**schema('report/definitionProperties','2.0.0'),'version':'4.0','datasetReference':{'byPath':{'path':'../Cards.SemanticModel'}}})
save('Cards.SemanticModel/definition.pbism',{'version':'1.0','settings':{}})
path=root/'results/model.csv'
with path.open() as f:
    reader=csv.reader(f)
    cols=next(reader)
    data=list(reader)
columns=[dict(name=c,sourceColumn=c,dataType='string' if c in cols[:3] else 'int64') for c in cols]
m=['#table(type table ['+','.join(c+('=text' if c in cols[:3] else '=Int64.Type') for c in cols)+'],{'+','.join('{'+','.join([json.dumps(v) for v in row[:3]]+row[3:])+'}' for row in data)+'})']
measures=[]
for name,col in zip(['Net USD bn','Accounts M','Below 660','660 to 719','720 plus','Prior USD bn','Prior M'],'volume accounts low_band mid_band high_band prev_volume prev_accounts'.split()):
    measures.append(dict(name=name,expression="CALCULATE(MAX('Purchases'["+col+"]),LASTNONBLANK('Purchases'[period],1))/100",formatString='#,0.00'))
for name,expr in [('Spend YoY','DIVIDE([Net USD bn]-[Prior USD bn],[Prior USD bn])'),('Accounts YoY','DIVIDE([Accounts M]-[Prior M],[Prior M])')]:
    measures.append(dict(name=name,expression=expr,formatString='0.00%'))
table=dict(name='Purchases',columns=columns,measures=measures,partitions=[dict(name='Purchases',mode='import',source=dict(type='m',expression=m))])
save('Cards.SemanticModel/model.bim',dict(name='Cards',compatibilityLevel=1600,model=dict(culture='en-US',defaultPowerBIDataSourceVersion='powerBI_V3',sourceQueryCulture='en-US',annotations=[dict(name='PBI_QueryOrder',value='["Purchases"]')],tables=[table])))
r='Cards.Report/definition/'
save(r+'version.json',{**schema('report/definition/versionMetadata'),'version':'2.0.0'})
save(r+'report.json',{**schema('report/definition/report','2.0.0'),'themeCollection':{'baseTheme':{'name':'CY24SU10','reportVersionAtImport':'5.59','type':'SharedResources'}}})
pg='a1010000000000000001'
save(r+'pages/pages.json',{**schema('report/definition/pagesMetadata'),'pageOrder':[pg],'activePageName':pg})
r+='pages/'+pg+'/'
save(r+'page.json',{**schema('report/definition/page','2.0.0'),'name':pg,'displayName':'US cards | Quarterly purchases','displayOption':'FitToPage','width':1280,'height':760})
def visual(i,t,x,y,w,h,**roles):
    name=f'{i:020x}'
    q={}
    for role,fields in roles.items():
        q[role]={'projections':[{'field':{('Column' if c in cols else 'Measure'):{'Expression':{'SourceRef':{'Entity':'Purchases'}},'Property':c}},'queryRef':'Purchases.'+c} for c in fields]}
    save(r+'visuals/'+name+'/visual.json',{**schema('report/definition/visualContainer','2.1.0'),'name':name,'position':dict(x=x,y=y,width=w,height=h,z=i,tabOrder=i),'visual':dict(visualType=t,query=dict(queryState=q))})
for i,n in enumerate(['Net USD bn','Spend YoY','Accounts M','Accounts YoY']):
    visual(i+1,'card',i*320,0,316,145,Values=[n])
visual(5,'clusteredColumnChart',0,155,520,320,Category=['period'],Y=['Prior USD bn','Net USD bn'])
visual(6,'slicer',1080,155,190,560,Values=['yr'])
visual(7,'tableEx',0,490,1060,260,Values=['period','Net USD bn','Spend YoY','Accounts M','Accounts YoY','Below 660','660 to 719','720 plus'])
visual(8,'clusteredBarChart',535,155,535,320,Category=['period'],Y=['Below 660','660 to 719','720 plus'])
