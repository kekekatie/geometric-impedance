import {drawing} from './art.mjs'
function leaves(){
  return '<path d="M32 58V26" stroke="#59814d" stroke-width="3"/><path d="M32 55Q9 55 9 39q19-1 23 16Zm1-6q1-15 23-16-7 17-23 16Z" fill="#86b76c"/>'
}
const plant={
  sunflower:leaves()+Array.from({length:12},(_,i)=>'<ellipse cx="32" cy="11" rx="4.3" ry="9" fill="#ffce4f" stroke-width="1.5" transform="rotate('+i*30+' 32 23)"/>').join('')+'<circle cx="32" cy="23" r="11" fill="#925937"/><path d="M28 20h1m6 5h1m-8 2h1m6-10h1" stroke="#ffc370"/>',
  bell:'<path d="M31 59Q18 1 33 6q4 0 11 4M24 31q-4-8-12-6m14-5q11-6 23 9M31 45Q20 40 11 43" stroke="#538158" stroke-width="3"/><path d="M30 59Q14 45 16 39q13 3 14 20Zm3 0q1-13 15-16-4 13-15 16Z" fill="#75b489"/>'+[[42,12,-32],[47,30,-25],[13,26,25],[13,43,39]].map(([x,y,r])=>'<g transform="translate('+x+' '+y+') rotate('+r+')"><path fill="#a994ee" d="M-5 4q5-11 10 0l4 9q-3 2-6-1-3 5-6 0-3 3-6 1Z"/><path d="M0 1v7" stroke="#ded0ff"/></g>').join(''),
  poppy:leaves()+'<path fill="#fa7651" d="M32 33Q4 30 7 13q4-6 13-1 12-15 19 0 10-10 15 0 8 19-22 21Z"/><path fill="#e85040" d="M12 20q9-9 20 1 13-10 21-2-2 18-21 18T12 20Z"/><circle cx="32" cy="21" r="5" fill="#2f4240"/>',
  lily:'<path fill="#90c68c" d="M56 47q-7 12-31 9T5 43q16-16 44-7 8 2 10 8l-13-1Z"/><path fill="#e587af" d="M32 43Q8 38 12 15q12 3 20 14 10-13 21-14 1 25-21 28Z"/><path fill="#ffd0dd" d="M32 42Q16 24 32 7q16 19 0 35Z"/><path fill="#f3a2c2" d="M32 45Q14 47 5 27q16 0 27 12 10-13 27-12-8 19-27 18Z"/>',
  hare:'<path fill="#ceab80" d="M20 30Q6-2 17 3q7 2 14 20h4Q42-1 52 5q5 6-7 26c12 32-39 35-25-1Z"/><path d="M24 23 18 10m23 13 7-12" stroke="#f8c3ad" stroke-width="3.5"/><ellipse fill="#fff1d5" cx="32" cy="45" rx="11" ry="8"/><path d="M24 33v2m16-2v2" stroke-width="4"/><path d="m29 41 3 3 3-3Zm3 3v3m-15-5-8-3m8 8-8 2m38-7 8-3m-8 8 8 2"/>',
  butterfly:[1,-1].map(scale=>'<g transform="translate(32 31) scale('+scale+' 1)"><path fill="#ffa248" d="M1 0C12-25 33-28 26-9L18 3C32 17 7 34 1 7Z"/><path fill="#ffc769" d="M2 2Q25-1 24-18 26-12 18 3L3 6Z"/><path d="M5 1 15-12m-9 16 12-1m-13 4 9 8M1-4q2-13 9-15"/><circle cx="13" cy="11" r="3" fill="#fffbe2"/></g>').join('')+'<path stroke-width="5" d="M32 25v18"/>',
  owl:'<path fill="#b78c64" d="M10 5 24 14q8-3 16 0L54 5l-4 21Q59 59 32 57 4 59 14 26Z"/><ellipse cx="32" cy="41" rx="11" ry="14" fill="#f5d8a2"/><circle cx="23" cy="26" r="11" fill="#fff9e9"/><circle cx="41" cy="26" r="11" fill="#fff9e9"/><circle cx="23" cy="26" r="4" fill="#263f44"/><circle cx="41" cy="26" r="4" fill="#263f44"/><path fill="#ffbf61" d="m28 34 4 6 4-6Z"/><path d="m24 43 3 2 2-2m5 0 3 2 2-2m-10 5 3 2 3-2"/>'
}
export function sketch(key){
  return plant[key]?'<svg class="art" aria-hidden="true" viewBox="0 0 64 64" stroke="#354240" fill="none" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round">'+plant[key]+'</svg>':drawing(key)
}
