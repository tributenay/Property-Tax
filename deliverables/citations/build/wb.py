import openpyxl,json,re,urllib.parse
p='/home/user/Property-Tax/deliverables/50_State_Property_Tax_Matrix_REVISED_FINAL.xlsx'
wb=openpyxl.load_workbook(p)
M={}
def add(u,rec):
    u=u.strip().rstrip(';,.')
    if not u.startswith('http'): return
    M.setdefault(u,[]).append(rec)
ws=wb['Sources']
for r in ws.iter_rows(min_row=2,values_only=True):
    st,ty,dom,title=[str(x or '') for x in r[:4]]; u=str(r[6] or '')
    add(u,{'sheet':'Sources','state':st,'type':ty,'title':title})
hdr=[c.value for c in wb['50-state matrix'][1]]
for row in wb['50-state matrix'].iter_rows(min_row=2):
    st=str(row[0].value or '')
    for c in row[1:]:
        v=str(c.value or '')+' '+((c.hyperlink.target or '') if c.hyperlink else '')
        for u in re.split(r'\s+|;%20|; ',v):
            u=re.sub(r'^https:/(?!/)','https://',u); u=re.sub(r'(%20)+$','',u)
            if u.startswith('http'): add(u,{'sheet':'50-state matrix','state':st,'type':str(hdr[c.column-1] or ''),'title':''})
for row in wb['Analyses'].iter_rows(min_row=2,values_only=True):
    for v in row:
        for u in re.split(r'\s+',str(v or '')):
            if u.startswith('http'): add(u,{'sheet':'Analyses','state':str(row[0] or ''),'type':'','title':''})
json.dump(M,open('wbmap.json','w'))
print(len(M))
