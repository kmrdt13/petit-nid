import React from 'react';
import {registerRoot, Still, staticFile} from 'remotion';

/* Palette « Sauge et terracotta » */
const BRAND='#1f4d3a', ACC='#c8553d', INK='#1b2420', SOFT='#eef1ea', VER='#2f7a55', CREAM='#fbfaf6';
const font=`@font-face{font-family:Figtree;font-weight:300 900;src:url(${staticFile('figtree-latin.woff2')}) format('woff2')}`;

/* Logo : la cigogne qui apporte le bébé (même dessin que public/favicon.svg) */
const Logo:React.FC<{size:number;tile?:boolean;bg?:string}>=({size,tile=true,bg=BRAND})=>(
  <svg viewBox="0 0 40 40" width={size} height={size}>
    {tile?<rect width="40" height="40" rx="10" fill={bg}/>:null}
    <g transform="translate(1.4 5) scale(.86)"><path d="M11.5 23.4 4.6 26M11.8 24.2 5.4 27.6" stroke="#e08a72" strokeWidth="1.3" strokeLinecap="round"/><path d="M12.4 21.2 8.4 21.4l.6 2 3.6.4z" fill="#e7ece6"/><path d="M14.6 21.4C13.4 16.8 11 12 7.6 8.2l2.1.1-.1-2.1 2 1.2.5-2.1 1.8 1.7.8-1.9 1.5 2.1c2.6 3.6 4.8 8.4 6.2 14.2z" fill="#f7f8f4"/><path d="M7.6 8.2l2.1.1-.1-2.1 2 1.2.5-2.1 1.8 1.7.8-1.9 1.5 2.1c.8 1.1 1.5 2.3 2.2 3.5-3.2.9-6.4.9-8.6-.2-.7-.9-1.4-1.6-2.2-2.3z" fill="#10241b"/><path d="M11.6 22.2c3.4-3.4 10.4-4 14.4-2 1.6.8 1.6 2.4 0 3.1-4 1.8-10.2 1.8-14 .5-.8-.4-.9-1.1-.4-1.6z" fill="#f7f8f4"/><path d="M24.2 20.8c2-1.4 4.2-2 6.2-1.7" fill="none" stroke="#f7f8f4" strokeWidth="2.8" strokeLinecap="round"/><circle cx="30.6" cy="19.2" r="2.2" fill="#f7f8f4"/><path d="M31.8 18.3l4.4 4.6-.7.6-4.5-3.3z" fill="#e0694f"/><circle cx="35.4" cy="27.6" r="3.6" fill="#f5eee2"/><circle cx="35.4" cy="28" r="1.6" fill="#f3c9a6"/><circle cx="35.6" cy="24.2" r="1.1" fill="#e0694f"/></g>
  </svg>
);
const Check:React.FC<{c:string}>=({c})=>(
  <svg viewBox="0 0 16 16" width={22} height={22}><path d="M8 1l2 1.6 2.5-.2.6 2.5 2 1.6-1 2.4.4 2.5-2.4.9-1.3 2.2L8 13.8 5.2 14.5 4 12.3l-2.4-.9.4-2.5-1-2.4 2-1.6.6-2.5 2.5.2z" fill={c}/><path d="M5 8.2l2 2 4-4.2" stroke="#fff" strokeWidth="1.8" fill="none" strokeLinecap="round" strokeLinejoin="round"/></svg>
);
const Pin:React.FC<{t:string;v?:boolean;x:number;y:number;hot?:boolean}>=({t,v,x,y,hot})=>(
  <div style={{position:'absolute',left:x,top:y,display:'flex',alignItems:'center',gap:6,height:46,padding:'0 18px',borderRadius:999,fontWeight:800,fontSize:24,
    background:hot?BRAND:'#fff',color:hot?'#fff':INK,boxShadow:'0 0 0 1px #1b242017, 0 8px 20px #1b242033',transform:hot?'scale(1.08)':'none'}}>
    {v?<Check c={hot?'#fff':VER}/>:null}{t}</div>
);

const OG:React.FC=()=>(
  <div style={{width:1200,height:630,background:BRAND,fontFamily:'Figtree',color:'#f3f6f1',position:'relative',overflow:'hidden',display:'flex'}}>
    <style>{font}</style>
    <div style={{padding:'64px 0 64px 72px',width:640,display:'flex',flexDirection:'column'}}>
      <div style={{display:'flex',alignItems:'center',gap:14,fontWeight:800,fontSize:38,letterSpacing:'-0.02em'}}><Logo size={64} bg="#2b644c"/>Petit Nid</div>
      <div style={{fontWeight:800,fontSize:64,lineHeight:1.04,letterSpacing:'-0.025em',marginTop:54}}>Une nounou vérifiée près de chez vous, au prix affiché.</div>
      <div style={{fontSize:27,color:'#c3d3c8',marginTop:26,lineHeight:1.35}}>Tarifs, places libres et horaires à jour. Assistantes maternelles de l'Oise.</div>
    </div>
    <div style={{position:'absolute',right:-50,top:64,width:560,height:500,borderRadius:40,background:SOFT,overflow:'hidden'}}>
      <svg width="560" height="500" style={{position:'absolute',inset:0}}>
        <g fill="none" stroke="#fff" strokeLinecap="round">
          <path d="M-20 190C120 170 220 240 330 210S500 150 600 170" strokeWidth="18"/>
          <path d="M170 -20C185 120 160 260 200 520" strokeWidth="12"/>
          <path d="M390 -20C375 140 430 300 400 520" strokeWidth="12"/>
          <path d="M-20 380C130 350 300 410 600 360" strokeWidth="9"/>
        </g>
        <circle cx="270" cy="250" r="170" fill="#1f4d3a0d" stroke={BRAND} strokeOpacity=".35" strokeWidth="3" strokeDasharray="10 12"/>
      </svg>
      <div style={{position:'absolute',left:248,top:228,width:44,height:44,borderRadius:'50%',background:ACC,border:'5px solid #fff',boxShadow:`0 0 0 14px ${ACC}33, 0 4px 14px #0004`}}/>
      <Pin t="4,05 €" v x={70} y={100}/>
      <Pin t="3,95 €" x={330} y={80}/>
      <Pin t="4,10 €" v hot x={320} y={300}/>
      <Pin t="4,25 €" v x={60} y={330}/>
      <Pin t="12,40 €" x={180} y={420}/>
    </div>
  </div>
);

const Icon:React.FC=()=>(
  <div style={{width:180,height:180,background:BRAND,display:'grid',placeItems:'center'}}><Logo size={180} tile={false}/></div>
);

const Root:React.FC=()=>(<>
  <Still id="og" component={OG} width={1200} height={630}/>
  <Still id="icon" component={Icon} width={180} height={180}/>
</>);
registerRoot(Root);
