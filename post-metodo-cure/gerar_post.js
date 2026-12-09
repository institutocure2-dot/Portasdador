// Uso: node gerar_post.js [print1.png] [print2.png] [saida.png]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [,, f1, f2, out = 'post-metodo-cure.png'] = process.argv;
const TOP = process.env.TOP || 'Trate a lesão, recupere a função...';
const BOTTOM = process.env.BOTTOM || '...mas cuide da pessoa como um todo.';
const src = f => f && fs.existsSync(f) ? 'data:image/' + path.extname(f).slice(1).replace('jpg','jpeg') + ';base64,' + fs.readFileSync(f).toString('base64') : null;
const a = src(f1), b = src(f2 || f1);
const frame = (img, txt) => `
 <div class="frame">${img ? `<img src="${img}">` : `<div class="ph"><span>PRINT DA AULA<br><small>(você na câmera)</small></span></div>`}
  <div class="cap">${txt}</div></div>`;
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;position:relative;background:#d9d4cc;font-family:Inter,sans-serif}
.bg{position:absolute;inset:-40px;background:${a?`url(${a}) center/cover`:'linear-gradient(160deg,#cfc8bd,#8f877c)'};filter:blur(28px) brightness(1.05);opacity:.85}
.wrap{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:22px}
.frame{position:relative;width:860px;height:640px;border:5px solid #111;overflow:hidden;background:#222}
.frame img{width:100%;height:100%;object-fit:cover}
.ph{width:100%;height:100%;display:flex;align-items:flex-start;justify-content:center;padding-top:150px;background:linear-gradient(160deg,#3a342e,#15120f);color:#ffffff55;font-weight:800;font-size:44px;text-align:center;letter-spacing:3px}
.ph small{font-size:26px;font-weight:500;letter-spacing:1px}
.cap{position:absolute;left:0;right:0;bottom:38px;padding:0 40px;text-align:center;font-family:'Inter Display',Inter;font-weight:800;font-style:italic;font-size:66px;line-height:1.08;color:#ffe14a;
 -webkit-text-stroke:3px #000;paint-order:stroke fill;text-shadow:0 4px 10px rgba(0,0,0,.6)}
</style></head><body><div class="bg"></div><div class="wrap">${frame(a,TOP)}${frame(b,BOTTOM)}</div></body></html>`;
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1350}});
await p.setContent(html,{waitUntil:'load'});await p.screenshot({path:out});await br.close();console.log('ok',out);})();
