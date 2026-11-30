import asyncio
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.goto('file:///home/claude/poker/index.html'); await pg.wait_for_timeout(300)
        await pg.fill('#in-name','Mahen'); await pg.click('#b-practice'); await pg.click('[data-f="sng6"]'); await pg.click('#b-create')
        for _ in range(2000):
            await pg.wait_for_timeout(100)
            h=await pg.evaluate("(()=>{const H=T.hand,me=mySeat(); if(T.status!=='play'||T.seats[me].o) return -1; if(H&&H.ph==='bet'&&H.turn===me){const L=legal(T,me); const r=Math.random(); if(r<0.35&&L.canRaise) doAct(me,'raise',L.minTo); else doAct(me,L.canCheck?'check':'call',0); afterChange();} return T.stats[myId][0];})()")
            if h==-1 or h>=14: break
        print('my hands', h)
        await pg.evaluate("closeSheet&&closeSheet(); openPlayerStats(myId)"); await pg.wait_for_timeout(300)
        print('ME:', (await pg.inner_text('#sheet')).replace('\n',' | ')[:400]); await pg.screenshot(path='shot_style_me.png')
        await pg.evaluate("openPlayerStats(T.seats.find(s=>s.id!==myId).id)"); await pg.wait_for_timeout(300)
        print('BOT:', (await pg.inner_text('#sheet')).replace('\n',' | ')[:200])
        print('row', await pg.evaluate("JSON.stringify(T.stats[myId])"), 'ERR', errs); await b.close()
asyncio.run(m())
