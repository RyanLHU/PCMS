// Set PUPPETEER_MODULE and CHROME_PATH to use a different local installation.
const pp = require(process.env.PUPPETEER_MODULE || '/Users/ryanlhu/.npm/_npx/e0d73ab2e0dfa94b/node_modules/puppeteer-core');
const fs = require('fs');
const path = require('path');
const {pathToFileURL} = require('url');
(async () => {
  const browser = await pp.launch({executablePath: process.env.CHROME_PATH || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true, args: ['--allow-file-access-from-files']});
  try {
    const page = await browser.newPage();
    const errors=[]; page.on('pageerror',e=>errors.push(e.message));
    await page.setViewport({width:1280,height:720});
    await page.goto(pathToFileURL(path.join(__dirname,'20261031 Codeforces Round 1111.html')).href);
    await page.evaluate(()=>document.fonts.ready);
    const result=await page.evaluate(()=>({slides:document.querySelectorAll('section').length,overflow:[...document.querySelectorAll('section')].flatMap((s,i)=>{
      const r=s.getBoundingClientRect();
      const bad=[...s.querySelectorAll('p,li,pre,table,h2,img,iframe')].filter(e=>{
        const a=e.getBoundingClientRect();
        return a.width && a.height && (a.bottom>r.bottom-20 || a.right>r.right-20 || a.left<r.left || e.tagName==='PRE'&&e.scrollWidth>e.clientWidth+1);
      });
      return bad.length?[{page:i+1,title:s.querySelector('h2')?.textContent,items:bad.map(e=>({tag:e.tagName,text:e.textContent.slice(0,60)}))}]:[];
    }),broken:[...document.images].filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.alt)}));
    console.log(JSON.stringify(result,null,2));
    const sections=await page.$$('section');
    const captures=await page.evaluate(()=>[...document.querySelectorAll('section')].flatMap((s,i)=>i===0||s.classList.contains('walkthrough')||/題意與固定|每次修改後/.test(s.querySelector('h2')?.textContent||'')?[i+1]:[]));
    const output=path.join(__dirname,'qa');fs.mkdirSync(output,{recursive:true});
    for(const i of captures){if(sections[i-1]){await page.evaluate(n=>{location.hash=String(n)},i);await new Promise(r=>setTimeout(r,140));await page.screenshot({path:path.join(output,'slide-'+i+'.png')});}}
    // Check every embedded animation, including data-URL iframes inside the offline deck.
    const frames=await page.$$('iframe');
    for(const handle of frames){
      const slideNumber=await handle.evaluate(e=>[...document.querySelectorAll('section')].indexOf(e.closest('section'))+1);
      await page.evaluate(n=>{location.hash=String(n)},slideNumber);await new Promise(r=>setTimeout(r,150));
      const frame=await handle.contentFrame();await frame.waitForSelector('#next');
      if(await frame.evaluate(()=>document.documentElement.scrollHeight>innerHeight+1))throw Error('Embedded panel clips content');
      const first=await frame.$eval('#count',e=>e.textContent);
      await frame.click('#next');const next=await frame.$eval('#count',e=>e.textContent);
      if(first===next)throw Error('Embedded step control did not advance');
      await frame.click('#reset');
      if(await frame.$eval('#count',e=>e.textContent)!==first)throw Error('Embedded reset failed');
    }
    console.log('Embedded animations checked:',frames.length);
    for(const key of ['a','b','c','d2','e','f']){
      await page.goto(pathToFileURL(path.join(__dirname,'example-'+key+'.html')).href);
      const count=Number((await page.$eval('#count',e=>e.textContent)).split('/')[1]);
      for(let i=1;i<count;i++)await page.click('#next');
      if(!await page.$eval('#next',e=>e.disabled))throw Error('Last frame is not bounded: '+key);
      await page.click('#prev');await page.click('#reset');
      await page.click('#play');await new Promise(r=>setTimeout(r,1950));
      if((await page.$eval('#count',e=>e.textContent)).startsWith('1 /'))throw Error('Playback failed: '+key);
      await page.click('#play');
      for(const width of [560,390]){
        await page.setViewport({width,height:720});
        if(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth))throw Error('Animation horizontal overflow: '+key);
      }
    }
    console.log('Standalone step, replay, playback and mobile checks passed; script errors:',errors);
    if(result.overflow.length||result.broken.length||errors.length)process.exitCode=1;
  } finally {await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
