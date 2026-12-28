// Use YYYY-MM-DD for dated events, YYYY for past seminars with only a year.
const events=[
 {date:'2027-03-14',type:'Tutorial',title:'Artificial Intelligence for Physics Research',host:'DPG Spring Meeting · Regensburg',body:'Sunday tutorial at the Condensed Matter Section (SKM) meeting. The session covers language models, running AI locally and building agents that retrieve and use scientific evidence.',url:'https://regensburg27.dpg-tagungen.de/',link:'Conference website'},
 {date:'2027-04-22',type:'Invited talk',title:'The Future of Physicists in the Age of AI',host:'Physikalischer Salon · Berlin',body:'18:30, Berlin local time. In this talk for the German Physical Society, I explore how AI is changing the work of physicists and which skills may matter most to people entering the profession.'},
 {date:'2026',type:'Invited talk',title:'Is AI a Tool or a Collaborator?',host:'ETH Zurich · Quantum Information Theory',body:'How can we reconstruct what an AI agent did during a scientific investigation? I discussed ways to organise research tasks, trace the evidence behind decisions and keep researchers in control of the workflow.'}
];
const today=new Date().toLocaleDateString('sv-SE',{timeZone:'Europe/Berlin'});
const el=id=>document.getElementById(id);
for(const e of events.sort((a,b)=>a.date.localeCompare(b.date))){
 const future=e.date>=today;
 const row=document.createElement('details');
 const d=e.date.length===4?e.date:new Date(e.date+'T12:00:00Z').toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric',timeZone:'UTC'});
 row.innerHTML='<summary><time datetime="'+e.date+'">'+d+'</time><span>'+e.title+'<small>'+e.host+'</small></span><em>'+e.type+'</em><b aria-hidden="true"></b></summary><div class="extra"><p>'+e.body+'</p>'+(e.url?'<a class="small" href="'+e.url+'">'+e.link+'</a>':'')+'</div>';
 if(future) el('next').append(row);else el('archive').prepend(row);
}
if(!el('next').childElementCount)el('next').textContent='No upcoming events announced.';
const toggle=el('toggle');
function menu(on){toggle.setAttribute('aria-expanded',String(on));el('menu').classList.toggle('open',on)}
toggle.onclick=()=>menu(!el('menu').classList.contains('open'));
el('menu').onclick=()=>menu(false);
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&el('menu').classList.contains('open')){menu(false);toggle.focus()}});
