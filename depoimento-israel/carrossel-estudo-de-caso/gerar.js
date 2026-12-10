// Carrossel "Estudo de caso: Israel" (1080x1350), mesmo estilo do carrossel "Por que a dor volta?"
const { chromium } = require('playwright');
const fs = require('fs');
const img = f => 'data:image/jpeg;base64,' + fs.readFileSync(f).toString('base64');
const N = 8;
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

.photo{position:absolute;background-size:cover}
.tl{display:grid;grid-template-columns:repeat(6,1fr);gap:12px;margin-top:50px}
.tl div{background:#fff;border-top:9px solid #c9c5bd;padding:24px 0 22px;text-align:center;font-weight:800;font-size:30px;color:#8a867f}
.tl div small{display:block;font-size:20px;letter-spacing:2px;font-weight:700;margin-bottom:6px}
.tl .on{border-top-color:#b3262e;color:#141414}
.tl .hit{background:#b3262e;border-top-color:#b3262e;color:#fff}
.tl .hit small{color:#fff}
.phase{display:flex;gap:28px;margin-top:34px;align-items:flex-start}
.phase b{flex:none;background:#141414;color:#fff;font-size:24px;letter-spacing:2px;padding:10px 16px;font-weight:800;min-width:210px;text-align:center}
.phase.r b{background:#b3262e}
.phase div{font-size:31px;line-height:1.4;color:#333}
.phase div strong{display:block;font-family:'Inter Display',Inter;font-size:40px;color:#141414;margin-bottom:4px;letter-spacing:-.5px}
.big{display:flex;align-items:center;gap:40px;margin:46px 0 10px}
.big .n{font-family:'Inter Display',Inter;font-weight:800;font-size:170px;letter-spacing:-6px;line-height:1}
.big .n.red{color:#b3262e}
.big .lab{font-size:24px;letter-spacing:3px;font-weight:800;color:#666;margin-top:6px}
.big .arr{font-size:90px;color:#b3262e;font-weight:800}
.quote{font-family:Caladea,'Liberation Serif',serif;font-style:italic;font-weight:700;font-size:60px;line-height:1.18;letter-spacing:-1px;color:#141414}
.quote .q{color:#b3262e;font-size:150px;line-height:.5;display:block;height:70px}
.who{margin-top:34px;font-size:30px;color:#555;font-weight:600}
.who b{color:#141414}
`;
const top = (i, right) => `<div class="top"><span>@dr.viniciusamaral</span><span class="${right?'brand':'cnt'}">${right||`${i} / ${N}`}</span></div>`;
const foot = (last) => `<div class="foot"><div class="logo"><div class="dot"></div>Amaral | Fisioterapia</div><span>${last?'Salve e compartilhe':'Arrasta →'}</span></div>`;
const slides = [
// 1 capa
`<div class="top"><span>@dr.viniciusamaral</span></div>
<div class="photo" style="right:0;top:0;bottom:0;width:560px;background-image:url(${img('foto-sorriso.jpg')});background-position:30% center"></div>
<div style="position:absolute;right:0;top:0;bottom:0;width:660px;background:linear-gradient(90deg,#f3f2ef 0%,#f3f2ef 15%,rgba(243,242,239,0) 45%)"></div>
<div class="content" style="right:420px;top:180px">
 <div class="eye">Estudo de caso</div><div class="bar"></div>
 <h1 style="font-size:90px">4 anos de dor ciática.<br>Zerou na <em>3ª semana.</em></h1>
 <p class="sub">O caso do Israel, 37 anos, etapa por etapa.</p>
</div>${foot()}`,
// 2 paciente
`${top(2)}<div class="content">
 <div class="eye">Etapa 1 · O paciente</div><div class="bar"></div>
 <h2>Quem <em>chegou</em> aqui.</h2>
 <div class="list" style="margin-top:40px">
  <div class="item"><b>1</b><div><strong>Israel, 37 anos</strong>Vendedor de granito e ajuda na produção da empresa.</div></div>
  <div class="item"><b>2</b><div><strong>Rotina de carga</strong>Pega peso, agacha e levanta o dia todo.</div></div>
  <div class="item" style="border:0"><b>3</b><div><strong>Queixa principal</strong>Dor nas costas que descia pela perna direita.</div></div>
 </div>
</div>${foot()}`,
// 3 historico
`${top(3)}<div class="content">
 <div class="eye">Etapa 2 · O histórico</div><div class="bar"></div>
 <h2>Uma dor que <em>sempre voltava.</em></h2>
 <div class="cycle" style="margin-top:44px">
  <div class="card"><div class="n">4 anos</div><h3>De dor</h3><p>Lombociatalgia recorrente.</p></div>
  <div class="card"><div class="n">7–8</div><h3>Nas crises</h3><p>Intensidade da dor, de 0 a 10.</p></div>
  <div class="card"><div class="n">Semanal</div><h3>Frequência</h3><p>Períodos com dor toda semana.</p></div>
  <div class="card"><div class="n">Deitado</div><h3>Impacto</h3><p>Chegava em casa e precisava deitar.</p></div>
 </div>
</div>${foot()}`,
// 4 tentativas
`${top(4)}<div class="content">
 <div class="eye">Etapa 3 · O que já tinha tentado</div><div class="bar"></div>
 <h2>Tudo aliviava.<br>Nada <em>resolvia.</em></h2>
 <div class="list" style="margin-top:36px">
  <div class="item"><b>1</b><div><strong>Academia</strong>Exercício físico por conta própria.</div></div>
  <div class="item"><b>2</b><div><strong>Medicamento</strong>Uso constante de remédio para a dor.</div></div>
  <div class="item" style="border:0"><b>3</b><div><strong>Injeção</strong>Nas crises mais fortes.</div></div>
 </div>
 <div class="note" style="margin-top:20px">Resolvia? <b>"Temporariamente."</b> O sintoma calava, mas a causa continuava lá.</div>
</div>${foot()}`,
// 5 tratamento
`${top(5)}<div class="content">
 <div class="eye">Etapa 4 · O tratamento</div><div class="bar"></div>
 <h2>6 semanas.<br>Sem dor desde a <em>3ª.</em></h2>
 <div class="tl">
  <div class="on"><small>SEM</small>1</div><div class="on"><small>SEM</small>2</div><div class="hit"><small>SEM</small>3</div>
  <div class="on"><small>SEM</small>4</div><div class="on"><small>SEM</small>5</div><div class="on"><small>SEM</small>6</div>
 </div>
 <div class="phase"><b>SEM 1–2</b><div><strong>Melhora rápida</strong>A dor foi diminuindo semana a semana.</div></div>
 <div class="phase r"><b>SEM 3</b><div><strong>Dor zero</strong>A dor deixou de aparecer.</div></div>
 <div class="phase"><b>SEM 4–6</b><div><strong>Consolidação</strong>Trabalho para a dor não voltar.</div></div>
</div>${foot()}`,
// 6 resultado
`${top(6)}<div class="content">
 <div class="eye">Etapa 5 · O resultado</div><div class="bar"></div>
 <h2>De 4 anos de dor<br>a <em>zero.</em></h2>
 <div class="big">
  <div><div class="n">7–8</div><div class="lab">DOR ANTES</div></div>
  <div class="arr">→</div>
  <div><div class="n red">0</div><div class="lab">DOR HOJE</div></div>
 </div>
 <div class="note">A prova real: fez uma mudança de casa, carregou caixas e abaixou muito, <b>sem dor</b>. Na mudança anterior, antes do tratamento, teve que ficar deitado.</div>
</div>${foot()}`,
// 7 licao
`${top(7)}<div class="content">
 <div class="eye">O que esse caso ensina</div><div class="bar"></div>
 <h2>Dor que volta <em>não é normal.</em></h2>
 <p class="sub">Quando o tratamento só cala o sintoma, a dor volta na próxima carga, na próxima viagem, na próxima mudança.</p>
 <div class="note">Tirar a dor é o começo. O tratamento termina quando ela <b>não volta</b> mais.</div>
</div>${foot()}`,
// 8 frase do paciente
`<div class="photo" style="left:0;right:0;top:0;height:600px;background-image:url(${img('foto-fala.jpg')});background-position:center 35%"></div>
<div style="position:absolute;left:0;right:0;top:400px;height:200px;background:linear-gradient(180deg,rgba(243,242,239,0),#f3f2ef)"></div>
<div class="top" style="color:#fff"><span style="background:#b3262e;padding:8px 18px">@dr.viniciusamaral</span><span class="cnt" style="background:#f3f2ef;padding:8px 16px">${N} / ${N}</span></div>
<div class="content" style="top:560px;bottom:150px;justify-content:flex-start">
 <div class="quote"><span class="q">“</span>O que me surpreendeu foi o resultado rápido. Achei que ia ser demorado, mas <em>foi rápido.</em>”</div>
 <div class="who"><b>Israel, 37 anos</b> · paciente</div>
 <div class="cta" style="margin-top:38px">Método CURE <span>·</span> link na bio →</div>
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
