# Transcription of Merrow (MIT, (c) 2021 Jonah Davidson / Hangedman) "French Vanilla"
# ruleset patch writes, from QuestPatchBuild.cs + DataStore.cs. Output: per-option ROM writes.
import re, sys, json
ds = open(sys.argv[1], encoding='utf-8-sig').read()
def arr(name):
    m = re.search(r'public string\[\] ' + name + r'\s*=\s*\{(.*?)\};', ds, re.S)
    body = re.sub(r'//[^\n]*', '', m.group(1))
    return re.findall(r'"([^"]*)"', body)
spells = arr('spells')
dew = arr('newdewdropdesc'); inval = arr('invalidityLocations'); doors = arr('unlockedDoorData')
enc = arr('encountervalues'); cexp = arr('combatexpdisplay'); mam = arr('mammonbackwarddoordata')
reb = [0,240,280, 1,190,220, 3,50,100, 5,168,190, 9,50,60, 14,330,290, 15,290,310, 16,310,300,
       20,320,290, 23,460,350, 28,280,260, 30,365,350, 31,374,340, 34,382,330, 51,420,400,
       53,180,220, 55,250,300, 59,100,250]
punct = {33:(80,10),63:(80,11),40:(80,12),41:(80,13),91:(80,14),93:(80,15)}
special = {32:127,35:224,36:240,37:255}
def translate(s):
    out=''; last=-1
    for ch in s:
        v=ord(ch)
        if 48<=v<=57: row,c=80,v-48
        elif 65<=v<=90: row,c=81,v-65
        elif 97<=v<=122: row,c=82,v-97
        elif v in punct: row,c=punct[v]
        elif v in special: out+='%02X'%special[v]; continue
        else: raise SystemExit('bad char '+ch)
        if last!=row: last=row; out+=str(row)
        out+='%02X'%c
    return out
SPELLSTART, SPELLOFF, NSPELLS = 13941344, 68, 60
o = {}
def add(opt, addr, data): o.setdefault(opt, []).append((int(addr,16) if isinstance(addr,str) else addr, data.upper()))
for i in range(18):
    add('rebalance', int(spells[reb[i*3]*4+2]) + 12, '%04X' % reb[i*3+2])
add('fixes', '667260', '000000060000000100000001')   # Merrow skelebat lag-crash fix (in every patch)
add('droplimit', '0042B1', '42')
for loc in inval: add('invalidity', loc, '00')
for z in range(SPELLSTART+15, SPELLOFF*NSPELLS+SPELLSTART, SPELLOFF): add('accuracy', z, '64')
add('wings', '022ECB', '00')
add('stats', '054908', '%04X%04X%04X%04X%04X%04X' % (50,50,15,15,5,5))
add('staffmp', '0050DB', '02')
add('shamwood', doors[19*2], doors[19*2+1])
add('dewdrop', 'D86B01', '14'); add('dewdrop', dew[0], dew[1]); add('dewdrop', dew[2], dew[3]); add('dewdrop', dew[4], dew[5])
add('spirits', '609970', 'A20800003208'); add('spirits', '56FAE0', 'C210000041E8')
add('encounter', enc[0], enc[3+1]); add('encounter', enc[1], enc[8+1]); add('encounter', enc[2], enc[13+1])
add('message', '060600', '00')
add('hud', '01F0AF', '00')
add('text', '06B268', 'A0C0' + translate(' Keep saving?%'))
for i in range(14): add('combatexp', cexp[i*2], cexp[i*2+1])
add('bossmp', 0xC8B4, ''.join(["3C028008","00056040","3C038005","2442BA80","006C1821","9463C2C0","944D0006","944F000A",
    "0003C043","01A34021","01F84821","A4480006","A449000A","A4480004","A4490008","8FBF0014","27BD0018","03E00008","00000000"]))
add('fixes', mam[0], mam[2])
assert len(dew[1])//2 == 75
json.dump({k:[[a,d] for a,d in v] for k,v in o.items()}, open(sys.argv[2],'w'), indent=0)
for k,v in o.items(): print(k, len(v), ' '.join('%06X:%d'%(a,len(d)//2) for a,d in v[:6]))
