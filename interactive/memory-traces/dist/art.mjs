const outlines={
  heart:'<path d="M12 21S2 15.4 2 8.6c0-5.4 6.4-7.2 10-2.6 3.6-4.6 10-2.8 10 2.6C22 15.4 12 21 12 21Z" fill="currentColor"/>',
  exchange:'<path d="M3 7h17m-4-4 4 4-4 4M21 17H4m4 4-4-4 4-4"/>',
  book:'<path d="M12 6Q7 3 2 5v14q5-2 10 1 5-3 10-1V5q-5-2-10 1v14"/>',
  lock:'<rect x="5" y="10" width="14" height="11" rx="2.5"/><path d="M8 10V7a4 4 0 018 0v3m-4 4v3"/>',
  tree:'<path d="M10 3 4 11h3l-5 7h16l-5-7h3L10 3Zm0 15v3m8-14 4 6h-2l3 5h-2"/>',
  city:'<path d="M4 21V4h10v17m0-12h6v12M8 8h2m-2 4h2m-2 4h2M2 21h20"/>',
  hills:'<path d="M2 19 10 5l8 14H2Zm12-8 3-4 6 12h-5M7 11l3 2 3-2"/>',
  edit:'<path d="m4 16 13-13a2 2 0 0 1 3 0l1 1a2 2 0 0 1 0 3L8 20l-5 1 1-5ZM15 5l4 4"/>',
  plus:'<path d="M5 12h14M12 5v14"/>', minus:'<path d="M5 12h14"/>',
  close:'<path d="m6 6 12 12m0-12L6 18"/>', check:'<path d="m4.5 12 5 5 10-10"/>',
  down:'<path d="m6 9 6 6 6-6"/>',
  zap:'<path d="M13.5 2 3.7 13.6h7.7L10.3 22l10-12h-7.9L13.5 2Z" fill="currentColor"/>',
  branch:'<path d="M6 8v9m12-9v1q0 4-5 4H9q-3 0-3 3"/><circle cx="6" cy="5" r="2.6"/><circle cx="18" cy="5" r="2.6"/><circle cx="6" cy="19" r="2.6"/>',
  play:'<path d="M6 4q0-2 2-1l13 8q1.4 1 0 2L8 21q-2 1-2-1Z" fill="currentColor" stroke="none"/>',
  pause:'<rect x="5" y="4" width="5" height="16" rx="1.4" fill="currentColor" stroke="none"/><rect x="14" y="4" width="5" height="16" rx="1.4" fill="currentColor" stroke="none"/>',
  next:'<path d="M5 5 15 12 5 19Z" fill="currentColor"/><path d="M19 5v14" stroke-width="2.5"/>',
  prev:'<path d="M19 5 9 12 19 19Z" fill="currentColor"/><path d="M5 5v14" stroke-width="2.5"/>',
  reset:'<path d="M3 4v6h6M3 10a9 9 0 1 1 2 8"/>',
  info:'<circle cx="12" cy="12" r="9.5"/><path d="M12 11v5m0-9v.5"/>',
  bulb:'<path d="M9 17c0-4-4-4-4-9a7 7 0 1 1 14 0c0 5-4 5-4 9Zm1 4h4m-2-4v-5m-2-2 2 2 2-2"/>',
  trash:'<path d="M3 6h18M9 6V3h6v3M5 6l1 15h12l1-15M10 10v7m4-7v7"/>',
  clock:'<circle cx="12" cy="12" r="9.5"/><path d="M12 6v6l4 2"/>',
  eyeOff:'<path d="m3 3 18 18M5.5 6.5Q3 8 1 12q8 12 17 5.5M9 5Q17 3 23 12l-2.5 3M9 9q-2 6 6 6"/>',
  path:'<circle cx="5" cy="6" r="2.5"/><circle cx="19" cy="18" r="2.5"/><path d="M7.5 6H17a3 3 0 0 1 0 6H7a3 3 0 0 0 0 6h9.5"/>',
  slots:'<rect x="3" y="5" width="7" height="14" rx="2"/><rect x="14" y="5" width="7" height="14" rx="2"/>'
}
export const icon=(name,size=18,cls='')=>'<svg class="ui '+cls+'" aria-hidden="true" width="'+size+'" height="'+size+'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'+outlines[name]+'</svg>'

const pictures={
 map:`<path fill="#fff0be" d="M5 14 22 7l19 7 17-6v41l-17 7-19-7-17 7z"/><path fill="#efce8b" d="M22 7v42l19 7V14Z"/><path fill="#8bb575" stroke="none" d="M6 28l9-8 6 3v14L6 45Zm36 7 15 2v11l-15 6Z"/><path stroke="#58a6ac" stroke-width="5" d="M7 49c9-8 12-1 22-8s4-14 12-18l15-7"/><path stroke-dasharray="2 5" d="M12 24q9-13 20 0t17 14"/><path stroke="#be4e31" stroke-width="3.5" d="m45 34 8 8m0-8-8 8"/><path d="m10 35 5-9 5 9z" fill="#487a54"/>`,
 storm:`<path fill="#93b0ce" d="M15 38C2 38 0 21 14 18c2-11 15-15 23-8 6-2 14 3 14 11 14 4 10 17-1 17z"/><path d="M7 29q5 5 12 2 6 6 17 0 10 4 20-3" stroke="none" fill="#657fa8"/><path d="M13 22q4-3 7-2 2-9 11-9" stroke="#e4eff6" stroke-width="3"/><path fill="#ffce45" d="m32 24-13 20h11l-5 16 22-25H36l7-11Z"/><path stroke="#5184aa" d="m13 43-3 6m38-6-3 6m10-6-2 4m-13 6-2 4"/>`,
 key:`<g transform="rotate(44 32 32)"><path fill="#edab36" d="M27 25v34l5 3h12v-9h-7v-5h5v-6h-5V25Z"/><path d="M31 29v27" stroke="#ffe793" stroke-width="3"/><path d="M15 15a9 9 0 0 1 7-9c3-10 17-10 20 0a9 9 0 0 1 4 16q-2 7-14 7t-14-7q-3-2-3-7" fill="#ffc352"/><circle cx="32" cy="13" r="6" fill="#fff8e7"/><path d="M19 15q0-5 4-5M23 30h18" stroke="#ffefa7" stroke-width="3"/><rect x="24" y="27" width="16" height="5" rx="2" fill="#ffce54"/></g><path d="M12 10v8m-4-4h8m35 27v6m-3-3h6" stroke="#d79236"/>`,
 fox:`<path fill="#e97b38" d="M13 32Q6 19 9 5q10 3 18 13h10Q46 8 55 5q3 14-4 27Z"/><path d="m15 14 3 13 6-5ZM49 14l-3 13-6-5Z" fill="#593e3c"/><path fill="#f58b3b" d="M32 16Q16 15 10 33L4 38l6 1-4 4c14 2 17 14 26 14s12-12 26-14l-4-4 6-1-6-5Q48 15 32 16Z"/><path fill="#fff4dd" stroke="none" d="M10 42q12-13 22 8 10-21 22-8-10 4-17 12h-9Q20 46 10 42Z"/><path fill="#303c3c" d="M27 49Q32 47 37 49q-5 11-10 0Z"/><path d="M21 32v3m22-3v3" stroke-width="4"/><path d="m17 29 4-2m26 2-4-2" stroke="#ffe2b1" stroke-width="3"/>`,
 flower:`<path d="M20 59Q20 37 10 24m17 35L46 18m-21 41 24-19M28 55V19" stroke="#568057" stroke-width="2.8"/><path fill="#8db778" d="M22 54Q8 51 6 36q14 1 16 18Zm10 2q2-11 23-8-10 10-23 8Zm0-25q2-10 7-10-2 8-7 10Z"/>`+[[13,23,'#ffb644'],[28,13,'#b39cda'],[48,20,'#fa947d'],[38,37,'#f8cd4d']].map(([x,y,c])=>'<g transform="translate('+x+' '+y+')" stroke-width="1.5"><path fill="'+c+'" d="M-4-4a4 4 0 0 1 8 0q8-1 5 6L6 4q1 8-6 5-7 3-6-5-9-6 2-8Z"/><circle r="3.6" cy="1" fill="#fff1ac"/></g>').join(''),
 meteor:`<path fill="#ff9e49" d="M6 44Q6 32 32 14l-5 10L59 4 40 37l11-6Q36 58 20 58 6 58 6 44Z"/><path fill="#ffe06a" stroke="none" d="M10 43q2-7 14-14l-2 8 26-22-15 24 6-2Q21 65 10 43Z"/><circle cx="21" cy="43" r="13" fill="#917b94"/><path d="M10 44q6 10 21 5-11 13-20 1Z" fill="#675c76" stroke="none"/><path stroke="#504459" stroke-width="3.6" d="M16 40h1m7 6h2m-4-11h1"/><path d="M13 6v12m-6-6h12m31 31v10m-5-5h10" stroke="#d5962d" stroke-width="2.6"/>`,
 book:`<path fill="#5d99ab" d="M12 9q0-4 6-4h34v53H17q-5 0-5-5Z"/><path fill="#fff0cf" d="M18 47h34v11H18c-8 0-8-11 0-11Z"/><path d="M19 5v42m6-30h21m-21 6h14M20 52h29"/><path fill="#eb7756" d="M34 48h8v13l-4-3-4 3Z"/>`,
 star:`<path fill="#ffcf52" d="m32 5 8 17 19 3-14 13 3 19-16-9-16 9 3-19L5 25l19-3Z"/><path d="m28 25 4-9m-16-5-4-5m39 8 5-5" stroke="#dd9436" stroke-width="3"/>`,
 note:`<g transform="rotate(-10 32 32)"><rect x="12" y="8" width="40" height="48" rx="4" fill="#fff0bf"/><path d="M20 23h24M20 32h24M20 41h15"/><rect x="23" y="4" width="18" height="10" rx="3" fill="#82b39b"/></g>`,
 pen:`<g transform="rotate(40 32 32)"><path fill="#ffcc56" d="M24 7h16v38l-8 16-8-16Z"/><path fill="#fa9576" d="M24 15V6q8-5 16 0v9Z"/><path d="M32 16v29M24 45h16M30 56h4"/></g>`,
 palette:`<path fill="#f6da9b" d="M35 6C-4 6-6 56 25 56q13 0 8-10c-5-9 6-15 12-10C65 45 67 6 35 6Z"/><circle cx="24" cy="41" r="5" fill="#fff"/><circle cx="16" cy="28" r="5" fill="#6cb2a5"/><circle cx="28" cy="17" r="5" fill="#f47e43"/><circle cx="45" cy="20" r="5" fill="#8a8ece"/>`,
 clock:`<circle cx="32" cy="32" r="26" fill="#76aeaf"/><circle cx="32" cy="32" r="21" fill="#fff6dc"/><path d="M32 17v15l10 5" stroke-width="3.2"/><circle cx="32" cy="32" r="3" fill="#ea7c43"/>`,
 sign:`<path fill="#9f8063" d="M29 35h6v24h-6Z"/><path fill="#e7774f" d="M5 45 32 5l27 40Z"/><path d="M32 21v9m0 6v1" stroke-width="4"/>`,
 coin:`<circle cx="32" cy="32" r="25" fill="#e5a337"/><circle cx="32" cy="32" r="20" fill="#ffda67"/><path fill="#fff4c1" d="m32 17 10 15-10 15-10-15Z"/>`,
 door:`<path fill="#c98b59" d="M12 57V26a20 20 0 0 1 40 0v31Z"/><path d="M20 12v45m12-50v50m12-45v45M8 57h48"/><circle cx="40" cy="36" r="5" fill="#ffcf66"/>`,
 bird:`<path fill="#ffb34c" d="m45 22 16 5-16 3Z"/><path fill="#8bb6d9" d="M3 44q15 0 19-23c2-16 28-16 28 5Q50 66 3 44Z"/><circle cx="41" cy="21" r="2"/><path fill="#6093c4" d="M8 38q16-19 28-8Q30 46 8 38Z"/><path d="M29 50v6h5m4-8v8h5"/>`,
 music:`<path fill="#b7abdf" d="M20 44V16l32-9v35q-6 14-17 5-5-11 12-11V19l-22 6v24C19 62 3 58 7 48q4-7 13-4Z"/>`,
}
export const artNames={map:'Map',storm:'Storm',key:'Key',fox:'Fox',flower:'Flowers',meteor:'Meteor',book:'Book',star:'Star',note:'Note',pen:'Pencil',palette:'Palette',clock:'Clock',sign:'Warning',coin:'Coin',door:'Door',bird:'Bird',music:'Music'}
export const drawing=(name)=>'<svg class="art" aria-hidden="true" viewBox="0 0 64 64" stroke="#354240" fill="none" stroke-width="2.3" stroke-linejoin="round" stroke-linecap="round">'+(pictures[name]||pictures.star)+'</svg>'

// The route and the artwork scale with the number of stops.
export function landscape(theme){
  const sunset=theme==='sunset'
  const city=theme==='city'
  const colours=sunset?
    ['#ffdfbb','#f4c18c','#dba89e','#c38f93','#996c7d','#6d626b','#554d5e']:
    city?['#e2e9fe','#ffd8a9','#bfcde1','#b4c1d3','#9caec1','#758f99','#557482']:
    ['#d9eeef','#ffdb87','#b4cfd1','#a3c4b7','#83ae98','#518775','#2c6059']
  const [sky,sun,peak,hill,mid,near,deep]=colours
  const noise=(n)=>Math.abs(Math.sin(n*331.73+12.45)*438.3)%1
  const pines=(n,y,base,scale,colour,seed)=>Array.from({length:n},(_,i)=>{
    const x=(i+noise(i))*(1200/n),j=i+seed
    const h=scale*(0.24+noise(j)*0.8)*(0.34+0.8*Math.pow(Math.abs(x-600)/600,3)+0.35*Math.cos(x/62))
    const v=base+Math.cos((x-550)/y)*13+noise(j+2)*9
    return '<use href="#pine" fill="'+colour+'" transform="translate('+x.toFixed(1)+' '+v.toFixed(1)+') scale('+(Math.max(8,h)/100).toFixed(3)+')"/>'
  }).join('')
  const skyline=(n,color,y,seed)=>Array.from({length:n},(_,i)=>{
    const width=1200/n+1, x=i*(width-1), h=Math.round(20+noise(i+seed)*y)
    return '<g transform="translate('+x+' '+(152-h)+')"><path fill="'+color+'" d="M0 0h5v-4h11v4H'+width+'v'+h+'H0Z"/><path stroke="#fff4d2" stroke-width="3" stroke-dasharray="4 6" opacity=".5" d="M6 8v'+h+'M15 8v'+h+'"/></g>'
  }).join('')
  return `<svg class="land" aria-hidden="true" viewBox="0 0 1200 156" preserveAspectRatio="none">
   <defs>
    <linearGradient id="air" x2="0" y2="1"><stop stop-color="#fff"/><stop offset=".41" stop-color="${sky}"/><stop offset=".69" stop-color="#fff3cc"/></linearGradient>
    <linearGradient id="ground" x2="0" y2="1"><stop offset=".75" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient>
    <path id="pine" d="M-2 1v-16l-24 2 13-17-9 1 14-18-11 3 13-23-7 2 13-35 12 33-5-1 11 22-10-3 14 20-10-2 14 19-24-3V1Z"/>
    <path id="cloud" d="M0 10q1-7 17-7 3-12 15-6 16-18 31 3 17-2 21 10Z"/>
   </defs>
   <path fill="url(#air)" d="M0 0H1200V156H0Z"/>
   <circle cx="810" cy="48" r="32" fill="${sun}" opacity=".28"/>
   <circle cx="810" cy="48" r="24" fill="${sun}"/>
   <g fill="white" opacity=".89"><use href="#cloud" transform="translate(105 38)"/><use href="#cloud" transform="translate(462 37) scale(.72)"/><use href="#cloud" transform="translate(820 54) scale(.63)"/><use href="#cloud" transform="translate(1060 38)"/></g>
   <path fill="${peak}" opacity=".66" d="M0 48 56 66 110 62 166 83 234 58 259 62 310 32 342 56 386 21 439 70 487 51 520 76 601 68 640 53 726 86 824 75 914 33 970 75 1010 48 1056 71 1120 39 1200 60V156H0Z"/>
   <path fill="#fff" opacity=".83" d="m310 32-27 16 24-6 5 5 4-6 11 4Zm76-11-29 23 18-6 3 6 9-9 8 7 9-2Zm528 12-30 14 13-1 6 4 9-8 10 5 3-3 12 6Z"/>
   <path fill="${hill}" opacity=".8" d="M0 64Q113 50 192 89T380 82T575 86Q651 104 729 72T908 85Q981 107 1038 80T1200 48V156H0Z"/>
   ${city?skyline(60,hill,67,9):pines(180,65,122,50,mid,14)}
   <path fill="${mid}" d="M0 86 Q110 91 157 113T356 105Q439 81 530 102T706 112Q828 77 928 105T1080 100Q1152 72 1200 91V156H0Z"/>
   <path fill="${sky}" opacity=".86" d="M198 117H985l-143 21H380Z"/>
   <path stroke="white" opacity=".85" d="M455 121h125m50 7h45m-85-5h112m14-3h86"/>
   ${city?skyline(40,near,47,21):pines(98,86,140,72,near,17)}
   <path fill="${near}" d="M0 107Q108 114 235 126T490 152Q766 144 913 127T1200 99V156H0Z"/>
   ${pines(60,60,158,91,deep,41)}
   <g fill="${deep}"><use href="#pine" transform="translate(16 149) scale(1.25)"/><use href="#pine" transform="translate(51 148) scale(.85)"/><use href="#pine" transform="translate(1192 147) scale(1.42)"/><use href="#pine" transform="translate(1160 139) scale(.88)"/></g>
   <path fill="url(#ground)" d="M0 0H1200V156H0Z"/>
   <g stroke="${deep}" fill="none" stroke-linecap="round" stroke-width="1.55"><path d="M205 35q6 0 8 5 1-5 8-6m7 10q4 0 6 3 1-4 5-4m-54 4q5 0 6 3 1-4 5-5M981 28q8 0 10 5 1-6 8-6m7 12q5 0 6 3 1-4 5-5"/></g>
  </svg>`
}
