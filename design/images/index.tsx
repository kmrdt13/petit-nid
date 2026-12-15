import React from 'react';
import {registerRoot, Composition, Still, staticFile} from 'remotion';

const BRAND='#2a2470', ACC='#ff6a4d', ACCB='#cf3d1d';
const font=`@font-face{font-family:Figtree;font-weight:300 900;src:url(${staticFile('figtree-latin.woff2')}) format('woff2')}`;

const Logo:React.FC<{size:number}>=({size})=>(
  <svg viewBox="0 0 40 40" width={size} height={size}>
    <path d="M4 22c4 9 28 9 32 0" fill="none" stroke={ACC} strokeWidth="4" strokeLinecap="round"/>
    <path d="M7 22c5-3 21-3 26 0" fill="none" stroke="#ffb59f" strokeWidth="3" strokeLinecap="round"/>
    <circle cx="15" cy="17" r="5" fill="#fff"/><circle cx="25" cy="16" r="6" fill="#fff"/>
  </svg>
);

const Pill:React.FC<{t:string;v?:boolean;x:number;y:number;hot?:boolean}>=({t,v,x,y,hot})=>(
  <div style={{position:'absolute',left:x,top:y,padding:'10px 16px',borderRadius:999,fontWeight:800,fontSize:26,
    background:hot?ACCB:v?BRAND:'#fff',color:v||hot?'#fff':BRAND,border:`3px solid ${v||hot?'#fff':BRAND}`,boxShadow:'0 6px 16px #1b1a3340'}}>{t}</div>
);

const OG:React.FC=()=>(
  <div style={{width:1200,height:630,background:BRAND,fontFamily:'Figtree',color:'#fff',position:'relative',overflow:'hidden',display:'flex'}}>
    <style>{font}</style>
    <div style={{padding:'64px 0 64px 72px',width:660,display:'flex',flexDirection:'column'}}>
      <div style={{display:'flex',alignItems:'center',gap:16,fontWeight:800,fontSize:40}}><Logo size={64}/>Petit Nid</div>
      <div style={{fontWeight:800,fontSize:64,lineHeight:1.05,letterSpacing:'-0.01em',marginTop:56}}>Une nounou vérifiée près de chez vous, au prix affiché.</div>
      <div style={{fontSize:28,color:'#d6d3ff',marginTop:28,lineHeight:1.35}}>Tarifs, places libres et horaires à jour. Assistantes maternelles de l'Oise.</div>
    </div>
    <div style={{position:'absolute',right:-40,top:70,width:560,height:500,borderRadius:40,background:'#f6f5ff',overflow:'hidden'}}>
      <svg width="560" height="500" style={{position:'absolute',inset:0}}>
        <path d="M-20 120 C 140 160, 260 260, 600 330" stroke="#9fc3ff" strokeWidth="26" fill="none" strokeLinecap="round"/>
        <circle cx="250" cy="250" r="190" fill="#ff6a4d14" stroke={ACC} strokeWidth="3" strokeDasharray="10 10"/>
      </svg>
      <div style={{position:'absolute',left:226,top:226,width:48,height:48,borderRadius:'50%',background:ACC,border:'4px solid #fff',boxShadow:'0 4px 14px #0004'}}/>
      <Pill t="4,10€" v x={90} y={110}/>
      <Pill t="4,25€" v x={300} y={150}/>
      <Pill t="3,95€" x={120} y={300} />
      <Pill t="4,30€" hot x={320} y={320}/>
      <Pill t="12,40€" v x={60} y={400}/>
    </div>
  </div>
);

const Icon:React.FC=()=>(
  <div style={{width:180,height:180,background:BRAND,display:'grid',placeItems:'center'}}><Logo size={140}/></div>
);

const Root:React.FC=()=>(<>
  <Still id="og" component={OG} width={1200} height={630}/>
  <Still id="icon" component={Icon} width={180} height={180}/>
</>);
registerRoot(Root);
