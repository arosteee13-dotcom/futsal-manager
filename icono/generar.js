// Genera icono/icono.svg con la cabeza del motor PFV del juego y el traje del entrenador (mfMan)
const fs=require('fs'),path=require('path');
const L=fs.readFileSync(path.join(__dirname,'..','index.html'),'utf8').split('\n');
const ini=L.findIndex(l=>l.startsWith('const PFV = (() => {'));
const fin=L.findIndex((l,i)=>i>ini&&l.startsWith('const PFVPais'));
let src=L.slice(ini,fin).join('\n');
src=src.slice(0,src.lastIndexOf('})();')+5);
const PFV=new Function('window',src+'\nreturn PFV;')({});
const av={piel:'#e6b183',pelo:'corto',peloColor:'#3a2418',barba:'ninguna',ojosColor:'#182c55'};
const head=PFV.svg(Object.assign({mechaColor:null,barbaColor:null,cejasColor:null,camiseta:'#252a40',camiseta2:null,sinCuerpo:true},av),'contento',190,null)
  .replace('<svg','<svg x="15" y="0"');
// cuerpo: mismas piezas que mfMan en index.html, sin brazos
const m=L.findIndex(l=>l.includes('function mfMan('));
const body=new Function('av','c1','c2',L.slice(L.findIndex((l,i)=>i>m&&l.trim().startsWith('var O=')),L.findIndex((l,i)=>i>m&&l.includes('+\'<g class="arm">'))).join('\n').replace(/\+'<path d="M52 56Q22[^\n]*\n[^\n]*M10 196q[^']*'\+O\+'\/>'/,"").replace(/\+'<path d="M10 196q[^\n]*/,'')+';return b;')(av,'#3a2fd0','#f2d02e');
const svg=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="-5 -8 230 230" width="512" height="512">
<defs><radialGradient id="bgI" cx=".5" cy=".4" r=".75"><stop offset="0" stop-color="#2b45c8"/><stop offset="1" stop-color="#030a3a"/></radialGradient></defs>
<rect x="-5" y="-8" width="230" height="230" fill="url(#bgI)"/>
<g transform="translate(0 132)">${body}</g>
${head}
</svg>`;
fs.writeFileSync(path.join(__dirname,'icono.svg'),svg);
