// Gera os slides do carrossel "Por que a dor volta?" (1080x1350)
const { chromium } = require('playwright');
const fs = require('fs');
const img = f => 'data:image/jpeg;base64,' + fs.readFileSync(f).toString('base64');
const N = 7;
const css = `
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;background:#f3f2ef;font-family:Inter,sans-serif;color:#141414;position:relative}
.top{position:absolute;top:70px;left:90px;right:90px;display:flex;justify-content:space-between;font-size:26px;z-index:5}
.top .cnt{color:#b3262e;font-weight:700;letter-spacing:4px}
.top .brand{color:#c4252c;font-weight:800;letter-spacing:5px}
.eye{color:#b3262e;font-weight:800;letter-spacing:6px;font-size:28px;text-transform:uppercase}
.bar{width:120px;height:8px;background:#b3262e;margin:28px 0 40px}
h1{font-family:'Inter Display',Inter;font-weight:800;font-size:96px;line-height:1.02;letter-spacing:-3px}
h2{font-family:'Inter Display',Inter;font-weight:800;font-size:72px;line-height:1.05;letter-spacing:-2px}
em{font-family:Caladea,'Liberation Serif',serif;font-style:italic;font-weight:700;color:#b3262e;letter-spacing:-1px}
.sub{font-size:36px;line-height:1.4;color:#333;margin-top:40px}
.content{position:absolute;left:90px;right:90px;top:200px;bottom:170px;display:flex;flex-direction:column;justify-content:center}
.card{background:#fff;border-top:9px solid #b3262e;padding:50px 50px;margin-bottom:40px}
.card .n{color:#b3262e;font-weight:800;font-size:58px;line-height:1}
.card h3{font-family:'Inter Display',Inter;font-weight:800;font-size:56px;margin:14px 0 10px;letter-spacing:-1px}
.card p{font-size:34px;color:#222;line-height:1.35}
.card small{display:block;font-size:29px;color:#666;margin-top:12px;line-height:1.4}
.foot{position:absolute;left:90px;right:90px;bottom:70px;display:flex;justify-content:space-between;align-items:center;font-size:26px;font-weight:700;z-index:5}
.foot .logo{display:flex;align-items:center;gap:14px}
.foot .dot{width:22px;height:22px;border-radius:50%;background:conic-gradient(#b3262e 0 50%,#1c1c24 50% 100%)}
.cycle{display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:10px}
.cycle .card{margin:0;padding:32px 34px}
.cycle .card h3{font-size:40px}
.note{margin-top:40px;font-size:31px;line-height:1.45;color:#222;border-left:8px solid #b3262e;padding-left:28px}
.list .item{display:flex;gap:30px;padding:30px 0;border-bottom:2px solid #d8d5cf;align-items:flex-start}
.list .item b{color:#b3262e;font-weight:800;font-size:46px;width:50px;flex:none;line-height:1.1}
.list .item div{font-size:31px;line-height:1.4;color:#333}
.list .item div strong{display:block;font-family:'Inter Display',Inter;font-size:42px;color:#141414;margin-bottom:6px;letter-spacing:-.5px}
.cta{display:inline-flex;gap:18px;align-items:center;background:#141414;color:#fff;font-size:31px;font-weight:600;padding:28px 40px;margin-top:50px}
.cta span{color:#b3262e}
`;
const top = (i, right) => `<div class="top"><span>@dr.viniciusamaral</span><span class="${right?'brand':'cnt'}">${right||`${i} / ${N}`}</span></div>`;
const foot = (last) => `<div class="foot"><div class="logo"><div class="dot"></div>Amaral | Fisioterapia</div><span>${last?'Salve e compartilhe':'Arrasta →'}</span></div>`;
const slides = [
// 1 capa
`<div class="top"><span>@dr.viniciusamaral</span></div>
<div style="position:absolute;right:0;top:0;bottom:0;width:520px;background:url(${img('foto-escrevendo.jpg')}) 38% center/cover"></div>
<div style="position:absolute;right:0;top:0;bottom:0;width:620px;background:linear-gradient(90deg,#f3f2ef 0%,#f3f2ef 16%,rgba(243,242,239,0) 45%)"></div>
<div class="content" style="right:430px;top:180px">
 <div class="eye">Método CURE</div><div class="bar"></div>
 <h1>Você tirou<br>a dor.<br>Mas ela<br><em>voltou.</em></h1>
 <p class="sub">Por que isso acontece e como evitar a recidiva no seu paciente.</p>
</div>${foot()}`,
// 2
`${top(2)}<div class="content">
 <div class="eye">O erro mais comum</div><div class="bar"></div>
 <h2>A dor é <em>consequência,</em><br>não a causa.</h2>
 <p class="sub">Ela é o resultado de uma disfunção que muitas vezes vem há anos, longe de onde dói.</p>
 <div class="note">Na bursite, tratar só a bursa inflamada até alivia o sintoma. Mas o que sobrecarregou aquele ombro continua lá.</div>
</div>${foot()}`,
// 3 ciclo
`${top(3)}<div class="content">
 <div class="eye">O ciclo da dor</div><div class="bar"></div>
 <h2 style="font-size:64px">Um alimenta o <em>outro.</em></h2>
 <div class="cycle" style="margin-top:44px">
  <div class="card"><div class="n">1</div><h3>Restrição articular</h3><p>A vértebra não roda como deveria.</p></div>
  <div class="card"><div class="n">2</div><h3>Músculo protege</h3><p>Contrai, encurta e se adapta.</p></div>
  <div class="card"><div class="n">3</div><h3>Aderência</h3><p>A fáscia também se adapta e "enruga".</p></div>
  <div class="card"><div class="n">4</div><h3>Menos movimento</h3><p>…e o ciclo recomeça.</p></div>
 </div>
 <div class="note">Manipulou e melhorou? Se não liberou as camadas, em poucas semanas a dor volta.</div>
</div>${foot()}`,
// 4 camadas 1-2
`${top(4)}<div class="content">
 <div class="eye">As 4 camadas</div>
 <div class="card" style="margin-top:40px"><div class="n">1</div><h3>Fáscia superficial</h3><p>Pele e subcutâneo: sensibilidade, cicatrizes, aderências.</p><small>Massagem, liberação superficial, ventosa.</small></div>
 <div class="card"><div class="n">2</div><h3>Músculo</h3><p>Tensão, nódulos, encurtamentos.</p><small>Liberação miofascial, pontos-gatilho, contrai-relaxa.</small></div>
</div>${foot()}`,
// 5 camadas 3-4
`${top(5)}<div class="content">
 <div class="eye">As 4 camadas</div>
 <div class="card" style="margin-top:40px"><div class="n">3</div><h3>Fáscia profunda</h3><p>Como a região se conecta às cadeias.</p><small>Liberações mais profundas e amplas, em cadeia.</small></div>
 <div class="card"><div class="n">4</div><h3>Articulação</h3><p>Mobilidade e estabilidade. Compare os lados.</p><small>Mobilização, exercícios de mobilidade, manipulação.</small></div>
</div>${foot()}`,
// 6 princípios
`${top(6)}<div class="content">
 <div class="eye">Na prática</div><div class="bar"></div>
 <div class="list">
  <div class="item"><b>1</b><div><strong>Trate os vizinhos</strong>Não só onde dói: toda a região ao redor.</div></div>
  <div class="item"><b>2</b><div><strong>Da superfície ao profundo</strong>A ordem pode mudar. O essencial é passar por todas.</div></div>
  <div class="item"><b>3</b><div><strong>Respeite a irritabilidade</strong>Deixe a área da dor por último.</div></div>
  <div class="item" style="border:0"><b>4</b><div><strong>Meça sempre</strong>ADM e dor (0–10) antes e depois da sessão.</div></div>
 </div>
</div>${foot()}`,
// 7 CTA
`<div style="position:absolute;left:0;right:0;top:0;height:560px;background:url(${img('foto-pasta.jpg')}) center 40%/cover"></div>
<div style="position:absolute;left:0;right:0;top:360px;height:200px;background:linear-gradient(180deg,rgba(243,242,239,0),#f3f2ef)"></div>
<div class="content" style="top:560px;justify-content:flex-start;padding-top:20px">
 <div class="bar" style="margin-top:0"></div>
 <h2 style="font-size:70px">Tirar a dor é fácil.<br>O desafio é fazer com que ela <em>não volte.</em></h2>
 <div class="cta">Mentoria Método CURE <span>·</span> link na bio →</div>
</div>${foot(true)}`
];
(async () => {
  const br = await chromium.launch(); const p = await br.newPage({ viewport: { width: 1080, height: 1350 } });
  for (let i = 0; i < slides.length; i++) {
    await p.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body>${slides[i]}</body></html>`, { waitUntil: 'load' });
    await p.screenshot({ path: `slide-${i + 1}.png` });
  }
  await br.close(); console.log('ok', slides.length);
})();
