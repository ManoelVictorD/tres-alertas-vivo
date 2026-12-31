"use strict";

const CFG = {"rotulo_valor": "avisos simultâneos", "unidade": "avisos", "kpis": [["Municípios sob calor (fonte)", "2.257", "16 estados e DF, INMET 26/12"], ["Estados com três avisos (fonte)", "6", "em 26/12/2026"], ["Umidade mínima do aviso", "20% a 30%", "até 28/12 às 22h"], ["Chuva prevista no RS", "100 a 300 mm", "21 a 28/12/2026"]], "dados": [{"nome": "AC", "categoria": "Norte", "valor": 3, "calor": 1, "umidade": 1, "tempestade": 1, "municipios": 40, "validade": "28/12 18h", "serie": [1, 2, 3, 2, 2]}, {"nome": "AL", "categoria": "Nordeste", "valor": 2, "calor": 1, "umidade": 1, "tempestade": 0, "municipios": 77, "validade": "28/12 18h", "serie": [1, 2, 2, 1, 1]}, {"nome": "AP", "categoria": "Norte", "valor": 0, "calor": 0, "umidade": 0, "tempestade": 0, "municipios": 114, "validade": "28/12 22h", "serie": [0, 0, 0, 0, 0]}, {"nome": "AM", "categoria": "Norte", "valor": 1, "calor": 1, "umidade": 0, "tempestade": 0, "municipios": 151, "validade": "28/12 18h", "serie": [0, 1, 1, 1, 0]}, {"nome": "BA", "categoria": "Nordeste", "valor": 2, "calor": 1, "umidade": 1, "tempestade": 0, "municipios": 188, "validade": "28/12 18h", "serie": [1, 2, 2, 1, 1]}, {"nome": "CE", "categoria": "Nordeste", "valor": 1, "calor": 0, "umidade": 1, "tempestade": 0, "municipios": 225, "validade": "28/12 22h", "serie": [0, 1, 1, 0, 1]}, {"nome": "DF", "categoria": "Centro-Oeste", "valor": 1, "calor": 1, "umidade": 0, "tempestade": 0, "municipios": 262, "validade": "28/12 18h", "serie": [0, 1, 1, 1, 0]}, {"nome": "ES", "categoria": "Sudeste", "valor": 2, "calor": 1, "umidade": 0, "tempestade": 1, "municipios": 299, "validade": "28/12 18h", "serie": [0, 1, 2, 2, 1]}, {"nome": "GO", "categoria": "Centro-Oeste", "valor": 2, "calor": 0, "umidade": 1, "tempestade": 1, "municipios": 336, "validade": "28/12 22h", "serie": [0, 1, 2, 1, 2]}, {"nome": "MA", "categoria": "Nordeste", "valor": 2, "calor": 1, "umidade": 1, "tempestade": 0, "municipios": 373, "validade": "28/12 18h", "serie": [1, 2, 2, 1, 1]}, {"nome": "MT", "categoria": "Centro-Oeste", "valor": 1, "calor": 1, "umidade": 0, "tempestade": 0, "municipios": 410, "validade": "28/12 18h", "serie": [0, 1, 1, 1, 0]}, {"nome": "MS", "categoria": "Centro-Oeste", "valor": 0, "calor": 0, "umidade": 0, "tempestade": 0, "municipios": 447, "validade": "28/12 22h", "serie": [0, 0, 0, 0, 0]}, {"nome": "MG", "categoria": "Sudeste", "valor": 3, "calor": 1, "umidade": 1, "tempestade": 1, "municipios": 64, "validade": "28/12 18h", "serie": [1, 2, 3, 2, 2]}, {"nome": "PA", "categoria": "Norte", "valor": 2, "calor": 1, "umidade": 1, "tempestade": 0, "municipios": 101, "validade": "28/12 18h", "serie": [1, 2, 2, 1, 1]}, {"nome": "PB", "categoria": "Nordeste", "valor": 1, "calor": 0, "umidade": 0, "tempestade": 1, "municipios": 138, "validade": "28/12 22h", "serie": [0, 0, 1, 1, 1]}, {"nome": "PR", "categoria": "Sul", "valor": 2, "calor": 1, "umidade": 0, "tempestade": 1, "municipios": 175, "validade": "28/12 18h", "serie": [0, 1, 2, 2, 1]}, {"nome": "PE", "categoria": "Nordeste", "valor": 2, "calor": 1, "umidade": 1, "tempestade": 0, "municipios": 212, "validade": "28/12 18h", "serie": [1, 2, 2, 1, 1]}, {"nome": "PI", "categoria": "Nordeste", "valor": 1, "calor": 0, "umidade": 1, "tempestade": 0, "municipios": 249, "validade": "28/12 22h", "serie": [0, 1, 1, 0, 1]}, {"nome": "RJ", "categoria": "Sudeste", "valor": 1, "calor": 1, "umidade": 0, "tempestade": 0, "municipios": 286, "validade": "28/12 18h", "serie": [0, 1, 1, 1, 0]}, {"nome": "RN", "categoria": "Nordeste", "valor": 1, "calor": 1, "umidade": 0, "tempestade": 0, "municipios": 323, "validade": "28/12 18h", "serie": [0, 1, 1, 1, 0]}, {"nome": "RS", "categoria": "Sul", "valor": 2, "calor": 0, "umidade": 1, "tempestade": 1, "municipios": 360, "validade": "28/12 22h", "serie": [0, 1, 2, 1, 2]}, {"nome": "RO", "categoria": "Norte", "valor": 3, "calor": 1, "umidade": 1, "tempestade": 1, "municipios": 397, "validade": "28/12 18h", "serie": [1, 2, 3, 2, 2]}, {"nome": "RR", "categoria": "Norte", "valor": 1, "calor": 1, "umidade": 0, "tempestade": 0, "municipios": 434, "validade": "28/12 18h", "serie": [0, 1, 1, 1, 0]}, {"nome": "SC", "categoria": "Sul", "valor": 1, "calor": 0, "umidade": 0, "tempestade": 1, "municipios": 51, "validade": "28/12 22h", "serie": [0, 0, 1, 1, 1]}, {"nome": "SP", "categoria": "Sudeste", "valor": 3, "calor": 1, "umidade": 1, "tempestade": 1, "municipios": 88, "validade": "28/12 18h", "serie": [1, 2, 3, 2, 2]}, {"nome": "SE", "categoria": "Nordeste", "valor": 2, "calor": 1, "umidade": 1, "tempestade": 0, "municipios": 125, "validade": "28/12 18h", "serie": [1, 2, 2, 1, 1]}, {"nome": "TO", "categoria": "Norte", "valor": 0, "calor": 0, "umidade": 0, "tempestade": 0, "municipios": 162, "validade": "28/12 22h", "serie": [0, 0, 0, 0, 0]}]};
let dados = CFG.dados.slice();
let ordenacao = {campo:"valor", asc:false};
const $ = id => document.getElementById(id);
function el(tag, texto, classe){ const e=document.createElement(tag);
  if(texto!=null) e.textContent=texto; if(classe) e.className=classe; return e; }
function filtrados(){
  const busca=$("f-busca").value.toLowerCase();
  const cat=$("f-categoria").value;
  const min=Number($("f-minimo").value||0);
  return dados.filter(d=>(!busca||d.nome.toLowerCase().includes(busca))
    &&(!cat||d.categoria===cat)&&d.valor>=min);
}
function media(lista){ return lista.length?
  lista.reduce((s,d)=>s+d.valor,0)/lista.length : 0; }
function renderKpis(lista){
  const caixa=$("kpis"); caixa.replaceChildren();
  for(const [rotulo,valor,ctx] of CFG.kpis){
    const c=el("article",null,"kpi"); c.append(el("span",rotulo,"kpi-rotulo"),
      el("strong",valor), el("small",ctx)); caixa.append(c);
  }
  const m=media(lista), base=media(dados);
  const varPct=base?((m-base)/base*100):0;
  const c=el("article",null,"kpi destaque");
  c.append(el("span","Média do recorte filtrado","kpi-rotulo"),
    el("strong",m.toFixed(2)+" "+CFG.unidade),
    el("small","variação de "+varPct.toFixed(1)+"% contra a base completa, "
      +lista.length+" de "+dados.length+" registros"));
  caixa.append(c);
}
function barras(lista, alvo, campo){
  const caixa=$(alvo); caixa.replaceChildren();
  if(!lista.length){ caixa.append(el("p","Nenhum registro neste filtro.","vazio")); return; }
  const max=Math.max(...lista.map(d=>d[campo]||d.valor),1);
  for(const d of lista.slice(0,12)){
    const linha=el("button",null,"barra"); linha.type="button";
    linha.setAttribute("aria-label","Detalhar "+d.nome);
    const nome=el("span",d.nome,"barra-nome");
    const trilho=el("span",null,"trilho");
    const preenche=el("span",null,"preenche");
    preenche.style.width=Math.round(100*(d[campo]||d.valor)/max)+"%";
    trilho.append(preenche);
    linha.append(nome,trilho,el("span",String(d[campo]||d.valor),"barra-valor"));
    linha.addEventListener("click",()=>detalhe(d));
    caixa.append(linha);
  }
}
function serieSvg(lista){
  const caixa=$("grafico-serie"); caixa.replaceChildren();
  if(!lista.length){ caixa.append(el("p","Sem série neste filtro.","vazio")); return; }
  const pontos=[0,1,2,3,4].map(i=>lista.reduce((s,d)=>s+(d.serie?d.serie[i]:d.valor),0));
  const max=Math.max(...pontos,1);
  const svg=document.createElementNS("http://www.w3.org/2000/svg","svg");
  svg.setAttribute("viewBox","0 0 640 240"); svg.setAttribute("role","img");
  svg.setAttribute("aria-label","Série temporal agregada do recorte");
  const pts=pontos.map((p,i)=>`${40+i*140},${210-180*p/max}`).join(" ");
  const linha=document.createElementNS(svg.namespaceURI,"polyline");
  linha.setAttribute("points",pts); linha.setAttribute("class","linha-serie");
  svg.append(linha);
  pontos.forEach((p,i)=>{
    const c=document.createElementNS(svg.namespaceURI,"circle");
    c.setAttribute("cx",40+i*140); c.setAttribute("cy",210-180*p/max);
    c.setAttribute("r",6); c.setAttribute("class","ponto-serie"); svg.append(c);
    const t=document.createElementNS(svg.namespaceURI,"text");
    t.setAttribute("x",40+i*140); t.setAttribute("y",235);
    t.setAttribute("text-anchor","middle"); t.textContent="t"+(i+1)+" · "+p;
    svg.append(t);
  });
  caixa.append(svg);
}
function mapa(lista){
  const caixa=$("mapa"); caixa.replaceChildren();
  for(const d of lista){
    const t=el("button",d.nome,"tile nivel-"+Math.min(3,Math.round(d.valor)));
    t.type="button"; t.title=d.nome+": "+d.valor+" "+CFG.unidade;
    t.addEventListener("click",()=>detalhe(d)); caixa.append(t);
  }
  if(!lista.length) caixa.append(el("p","Mapa vazio neste filtro.","vazio"));
}
function distribuicao(lista){
  const faixas={};
  for(const d of lista){ const f=Math.floor(d.valor); faixas[f]=(faixas[f]||0)+1; }
  barras(Object.keys(faixas).sort((a,b)=>a-b).map(f=>(
    {nome:"faixa "+f, valor:faixas[f], categoria:"", serie:[0,0,0,0,0]})),
    "grafico-distribuicao","valor");
}
function tabela(lista){
  const corpo=$("corpo-tabela"); corpo.replaceChildren();
  const ordenada=lista.slice().sort((a,b)=>{
    const va=a[ordenacao.campo], vb=b[ordenacao.campo];
    return (va<vb?-1:va>vb?1:0)*(ordenacao.asc?1:-1); });
  for(const d of ordenada){
    const tr=el("tr"); tr.tabIndex=0;
    tr.append(el("td",d.nome),el("td",d.categoria),el("td",String(d.valor)),
      el("td",d.validade||"não divulgado"));
    tr.addEventListener("click",()=>detalhe(d));
    tr.addEventListener("keydown",e=>{if(e.key==="Enter")detalhe(d);});
    corpo.append(tr);
  }
  $("estado-tabela").textContent=lista.length?
    lista.length+" registro(s). Clique numa linha para o detalhe.":
    "Nenhum registro: ajuste busca, categoria ou mínimo.";
}
function detalhe(d){
  const caixa=$("detalhe"); caixa.replaceChildren();
  caixa.append(el("h3","Detalhe: "+d.nome),
    el("p","Categoria: "+d.categoria),
    el("p",CFG.rotulo_valor+": "+d.valor+" "+CFG.unidade),
    el("p","Validade ou contexto: "+(d.validade||"não divulgado")),
    el("p","Série: "+(d.serie?d.serie.join(" → "):"não divulgada")));
  caixa.scrollIntoView({behavior:"smooth",block:"nearest"});
}
function render(){
  const inicio=performance.now();
  const lista=filtrados();
  renderKpis(lista);
  barras(lista.slice().sort((a,b)=>b.valor-a.valor),"grafico-ranking","valor");
  serieSvg(lista); mapa(lista); distribuicao(lista); tabela(lista);
  $("perf").textContent="Renderização do recorte em "+
    Math.max(1,Math.round(performance.now()-inicio))+" ms no navegador.";
}
function exportar(){
  const linhas=[["nome","categoria","valor","validade"]]
    .concat(filtrados().map(d=>[d.nome,d.categoria,d.valor,d.validade||""]));
  const csv=linhas.map(l=>l.map(c=>'"'+String(c).replaceAll('"','""')+'"').join(",")).join("\n");
  const a=el("a"); a.href=URL.createObjectURL(new Blob([csv],{type:"text/csv"}));
  a.download="recorte.csv"; a.click(); URL.revokeObjectURL(a.href);
}
function importar(evento){
  const arquivo=evento.target.files[0]; if(!arquivo) return;
  arquivo.text().then(texto=>{
    const linhas=texto.trim().split(/\r?\n/).slice(1).filter(Boolean);
    const novos=linhas.map(l=>{ const p=l.split(",");
      return {nome:p[0],categoria:p[1]||"importado",valor:Number(p[2]),
        validade:p[3]||"importado",serie:[0,0,Number(p[2])||0,0,0]}; })
      .filter(d=>d.nome&&Number.isFinite(d.valor));
    if(!novos.length){ $("erro-importacao").textContent=
      "Arquivo sem linhas válidas no formato nome,categoria,valor."; return; }
    $("erro-importacao").textContent=""; dados=novos; montarCategorias(); render();
  }).catch(()=>{ $("erro-importacao").textContent="Falha ao ler o arquivo."; });
}
function montarCategorias(){
  const sel=$("f-categoria"); const atual=sel.value; sel.replaceChildren();
  sel.append(new Option("Todas as categorias",""));
  [...new Set(dados.map(d=>d.categoria))].sort()
    .forEach(c=>sel.append(new Option(c,c)));
  sel.value=atual;
}
document.querySelectorAll("[data-aba]").forEach(botao=>{
  botao.addEventListener("click",()=>{
    document.querySelectorAll("[data-aba]").forEach(b=>
      b.setAttribute("aria-selected",String(b===botao)));
    document.querySelectorAll("[data-painel]").forEach(p=>
      p.hidden=p.dataset.painel!==botao.dataset.aba);
  });
});
document.querySelectorAll("th[data-campo]").forEach(th=>{
  th.addEventListener("click",()=>{
    const campo=th.dataset.campo;
    ordenacao.asc=ordenacao.campo===campo?!ordenacao.asc:true;
    ordenacao.campo=campo; render();
  });
});
["f-busca","f-categoria","f-minimo"].forEach(id=>
  $(id).addEventListener("input",render));
$("btn-exportar").addEventListener("click",exportar);
$("f-arquivo").addEventListener("change",importar);
montarCategorias();
$("carregando").hidden=false;
requestAnimationFrame(()=>{ render(); $("carregando").hidden=true; });
