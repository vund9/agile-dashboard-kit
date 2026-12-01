'use strict';
const $=id=>document.getElementById(id);
const state={data:null,ms:2,manageScope:2,view:'jobs',page:1,pageSize:15,search:'',status:'',pic:'',kind:''};
const esc=x=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const url=x=>typeof x==='string'&&/^demo-reference\.html(?:#[A-Za-z0-9-]+)?$/.test(x)?x:'demo-reference.html';
const hours=x=>x==null?'—':new Intl.NumberFormat('vi-VN',{maximumFractionDigits:3}).format(x)+'h';
const dd=x=>x?x.slice(8,10)+'/'+x.slice(5,7):'—';
const fullDate=x=>x?dd(x)+'/'+x.slice(0,4):'—';
const norm=x=>String(x??'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/g,'d').replace(/Đ/g,'D').toLowerCase();
const statusMap={Done:['Xong nội bộ','done'],'Onsite Review':['Khách review','customer'],Confirming:['Chờ khách xác nhận','customer'],Doing:['Đang làm','doing'],Pending:['Tạm dừng','pending'],Upcoming:['Chưa bắt đầu','upcoming'],Upcomming:['Chưa bắt đầu','upcoming'],'Internal Review':['Review nội bộ','review'],InternalReview:['Review nội bộ','review'],Reconfirmation:['Cần kiểm tra lại','feedback'],Canceled:['Canceled','canceled'],Cancelled:['Canceled','canceled']};
const statusInfo=j=>statusMap[j.status]||[j.status||'Chưa rõ','upcoming'];
const isCanceled=j=>['Canceled','Cancelled'].includes(j.status);
const isAccepted=j=>j.issues.length===1&&j.issues[0].status==='Closed';
const isLate=j=>j.deadline_verified===true&&!!j.due&&j.due<state.data.cutoff&&!isCanceled(j)&&j.status!=='Done'&&!isAccepted(j);
const isCustomer=j=>statusInfo(j)[1]==='customer';
const isUnmapped=j=>j.issues.length!==1||j.estimate==null||j.kind==='Chưa rõ';
const badge=j=>{const [label,cls]=statusInfo(j);return `<span class="badge ${cls}" title="Trạng thái trong danh sách chương trình">${esc(label)}</span>`};
const selectedJobs=()=>state.data.jobs.filter(j=>j.milestone===state.ms);
const scopeJobs=()=>selectedJobs().filter(j=>!isCanceled(j));
let toastTimer,previousFocus;
function toast(message){$('toast').textContent=message;$('toast').hidden=false;clearTimeout(toastTimer);toastTimer=setTimeout(()=>$('toast').hidden=true,4200)}

function validateData(d){
 if(d?.demo!==true||d.version!==1||!Array.isArray(d.jobs)||!d.jobs.length||!/^\d{4}-\d{2}-\d{2}$/.test(d.cutoff)||!Number.isFinite(Date.parse(d.cutoff))||!Array.isArray(d.sources)||!Array.isArray(d.limitations)||d.limitations.some(x=>typeof x!=='string'))throw Error('Chỉ nạp snapshot demo hợp lệ (demo: true).');
 const ids=new Set(),str=(o,keys)=>keys.every(k=>typeof o[k]==='string');
 for(const j of d.jobs){
  if(!j||!/^DEMO[0-9]{3,}$/.test(j.id)||ids.has(j.id)||![1,2,3].includes(j.milestone)||!str(j,['title','pic','account','status','kind','client'])||!Array.isArray(j.steps)||j.steps.length!==5||!Array.isArray(j.tests)||j.tests.length!==3||![...j.steps,...j.tests].every(s=>s&&typeof s.label==='string'&&typeof s.done==='boolean')||!Array.isArray(j.issues)||!j.issues.every(i=>i&&str(i,['key','status','url']))||!Array.isArray(j.wbs)||!j.diff||typeof j.diff!=='object')throw Error('Job demo không hợp lệ. Hãy dùng data.json mẫu.');
  for(const k of ['start','due','completed_on'])if(j[k]!=null&&(!/^\d{4}-\d{2}-\d{2}$/.test(j[k])||!Number.isFinite(Date.parse(j[k]))))throw Error('Ngày không hợp lệ.');
  for(const k of ['estimate','dev_estimate','test_estimate'])if(j[k]!=null&&(!Number.isFinite(j[k])||j[k]<0))throw Error('Estimate không hợp lệ.');
  if(j.start&&j.due&&j.start>j.due)throw Error('Ngày bắt đầu phải trước hạn.');ids.add(j.id);
 }
 if(!d.sources.every(s=>s&&str(s,['label','role','url','captured_at'])))throw Error('Nguồn demo không hợp lệ.');
 // Recompute management totals from jobs; imported caches cannot contradict the list.
 const m=d.management,b=m?.burndown;
 if(!m||!b||!Array.isArray(m.links)||!m.links.every(l=>l&&str(l,['label','url']))||!Number.isFinite(Date.parse(b.start))||!Number.isFinite(Date.parse(b.end))||Date.parse(b.end)<=Date.parse(b.start)||!Array.isArray(b.series)||!b.series.every(p=>Number.isFinite(Date.parse(p.date))&&Number.isFinite(p.plan)&&(p.actual==null||Number.isFinite(p.actual))))throw Error('Manage/burndown không hợp lệ.');
 for(const k of ['baseline','anchor_remaining'])if(!Number.isFinite(b[k])||b[k]<0)throw Error('Baseline không hợp lệ.');
 m.scopes=[1,2,0].map(id=>{const jobs=d.jobs.filter(j=>!id||j.milestone===id),status={},pics=new Map(),effective_statuses=['Done','Onsite Review','InternalReview','Canceled'];for(const j of jobs){status[j.status]=(status[j.status]||0)+1;const k=j.account||'unassigned';const p=pics.get(k)||{account:k,name:j.pic||'Chưa phân công',count:0};p.count++;pics.set(k,p);}return {id,label:id?'Milestone '+id:'Toàn dự án',total:jobs.length,status,pics:[...pics.values()],effective_statuses,effective_done:jobs.filter(j=>effective_statuses.includes(j.status)).length};});
 const total=d.jobs.length,canceled=d.jobs.filter(isCanceled).length,done=d.jobs.filter(j=>j.status==='Done').length;
 Object.assign(b,{total,canceled,scope:total-canceled,done,remaining:total-canceled-done,scope_delta:total-canceled-b.baseline,invalid_done_dates:0,anomalies:[],report:d.cutoff});
 return d;
}
function setData(data){
 state.data=validateData(data);state.page=1;
 $('loading').hidden=true;$('error').hidden=true;$('app').hidden=false;
 $('snapshot-label').textContent='Mốc giả lập '+fullDate(data.cutoff);
 $('sync-status').textContent='Offline · Demo giả lập';
 $('sync-details').textContent='Toàn bộ job, nhân sự, lịch và số liệu được tạo giả lập. Không đồng bộ hoặc gửi dữ liệu ra ngoài. Nạp JSON chỉ áp dụng trong tab này; Reset demo để khôi phục.';
 const accounts=[...new Set(data.jobs.map(j=>j.account).filter(Boolean))].sort((a,b)=>data.jobs.find(j=>j.account===a).pic.localeCompare(data.jobs.find(j=>j.account===b).pic,'vi'));
 $('pic').innerHTML='<option value="">Mọi PIC</option>'+accounts.map(a=>`<option value="${esc(a)}">${esc(data.jobs.find(j=>j.account===a).pic)}</option>`).join('')+'<option value="unassigned">Chưa có PIC</option>';
 if(state.pic&&state.pic!=='unassigned'&&!accounts.includes(state.pic))state.pic='';$('pic').value=state.pic;
 render();
}
function filteredJobs(){
 return selectedJobs().filter(j=>{
  if(state.status==='canceled'){if(!isCanceled(j))return false}else if(isCanceled(j))return false;
  if(state.status==='late'&&!isLate(j))return false;
  if(state.status==='customer'&&!isCustomer(j))return false;
  if(!['','late','customer','canceled'].includes(state.status)&&statusInfo(j)[1]!==state.status)return false;
  if(state.pic==='unassigned'&&j.account)return false;
  if(state.pic&&state.pic!=='unassigned'&&j.account!==state.pic)return false;
  if(state.kind&&j.kind!==state.kind)return false;
  return !state.search||norm(j.id+' '+j.title+' '+j.pic).includes(norm(state.search));
 }).sort((a,b)=>{
  const p=j=>isLate(j)?0:isCustomer(j)?1:j.status==='Pending'?2:j.status==='Doing'?3:j.status==='Upcoming'?4:j.status==='Done'?8:5;
  return p(a)-p(b)||(a.due||'9999').localeCompare(b.due||'9999')||a.id.localeCompare(b.id);
 });
}
function renderStats(){
 const all=selectedJobs(),jobs=scopeJobs(),done=jobs.filter(j=>j.status==='Done').length,customer=jobs.filter(isCustomer).length,late=jobs.filter(isLate).length;
 const cards=[['Trong scope',jobs.length,'job',`${all.length-jobs.length} Canceled đã loại khỏi tổng`,'',''],['Xong nội bộ',done,'/ '+jobs.length,'Theo trạng thái trong danh sách','completed','done'],['Chờ khách',customer,'job','Review hoặc chờ xác nhận','','customer'],['Quá hạn',late,'job','Tính tới '+dd(state.data.cutoff),'warning','late']];
 $('stats').innerHTML=cards.map(([label,num,unit,caption,cls,filter])=>`<button class="stat-card ${cls} ${state.status===filter?'active':''}" data-filter="${filter}"><span class="stat-label">${label}<svg viewBox="0 0 20 20"><path d="m6 14 8-8M6 6h8v8"/></svg></span><strong class="stat-value">${num}<span>${unit}</span></strong><span class="stat-caption">${caption}</span></button>`).join('');
 $('stats').querySelectorAll('[data-filter]').forEach(b=>b.addEventListener('click',()=>{state.status=b.dataset.filter;$('status').value=state.status;state.page=1;showView('jobs')}));
 $('nav-risk-count').textContent=jobs.filter(j=>isLate(j)||isUnmapped(j)||!j.account||j.status==='Pending'||j.status==='Reconfirmation').length;
}
function compactSteps(j){
 const row=(label,steps,cls='')=>`<div class="step-line ${cls}" title="${esc(steps.map(s=>s.label+': '+(s.done?'xong':'chưa xong')).join(' · '))}"><span class="step-label">${label}</span><span class="step-track">${steps.map(s=>`<i class="${s.done?'done':''}"></i>`).join('')}</span><span class="step-number">${steps.filter(s=>s.done).length}/${steps.length}</span></div>`;
 return row('DEV',j.steps)+row('TEST',j.tests,'test');
}
function renderTable(){
 const jobs=filteredJobs(),pages=Math.max(1,Math.ceil(jobs.length/state.pageSize));state.page=Math.min(state.page,pages);
 const start=(state.page-1)*state.pageSize,chunk=jobs.slice(start,start+state.pageSize);
 $('job-count').textContent=jobs.length;
 $('scope-caption').textContent=`Nội bộ M${state.ms} · Cam kết ${state.ms<3?'C1':'C2'} · Ưu tiên việc cần xem trước`;
 $('job-rows').innerHTML=chunk.map(j=>`<tr tabindex="0" data-job="${esc(j.id)}" class="${isCanceled(j)?'row-canceled':''}" aria-label="Xem ${esc(j.id)}"><td><span class="job-id">${esc(j.id)}</span><span class="type-tag">${esc(j.kind)} · ${esc(j.rank||'—')}</span><div class="job-title">${esc(j.title)}</div></td><td class="pic-cell ${!j.pic?'pic-missing':''}" title="${esc(j.account||'Chưa có PIC trong danh sách')}">${esc(j.pic||'Chưa có')}</td><td>${compactSteps(j)}</td><td>${badge(j)}</td><td><span class="due-date ${isLate(j)?'due-late':''}" title="${j.due?'Kế hoạch WBS: '+fullDate(j.due):'Chưa khớp đủ lịch WBS cùng milestone'}">${dd(j.due)}${isLate(j)?'<span class="late-flag" title="Quá hạn WBS tại ngày chốt">🔥</span>':''}</span></td><td>${j.issues.length===1?`<a class="row-action" href="${esc(url(j.issues[0].url))}" target="_blank" rel="noopener" aria-label="Mở ${esc(j.issues[0].key)} trên Backlog" title="Mở Backlog">↗</a>`:'<span class="row-action" title="Cần kiểm tra mapping">·</span>'}</td></tr>`).join('');
 $('no-results').hidden=jobs.length>0;
 $('pagination-label').textContent=jobs.length?`${start+1}–${Math.min(start+state.pageSize,jobs.length)} / ${jobs.length} job`:'0 job';
 $('page-label').textContent=`${state.page} / ${pages}`;$('prev').disabled=state.page===1;$('next').disabled=state.page===pages;
 const hasFilter=state.search||state.status||state.pic||state.kind;$('clear-filters').hidden=!hasFilter;
 $('filter-note').hidden=state.status!=='canceled';$('filter-note').textContent='Canceled: giữ để đối chiếu, không tính vào scope và effort.';
 $('job-rows').querySelectorAll('[data-job]').forEach(row=>{row.addEventListener('click',e=>{if(!e.target.closest('a'))openJob(row.dataset.job)});row.addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&e.target===row){e.preventDefault();openJob(row.dataset.job)}})});
}
function renderTimeline(){
 const jobs=scopeJobs().filter(j=>j.start&&j.due).sort((a,b)=>a.start.localeCompare(b.start)||a.id.localeCompare(b.id));
 if(!jobs.length){$('timeline').innerHTML='<div class="timeline-empty">Chưa có lịch cho milestone này.</div>';return}
 const from=jobs.reduce((a,j)=>j.start<a?j.start:a,jobs[0].start),to=jobs.reduce((a,j)=>j.due>a?j.due:a,jobs[0].due);
 const day=86400000,ms=x=>Date.parse(x+'T00:00:00Z'),count=Math.round((ms(to)-ms(from))/day)+1;
 if(count>90){$('timeline').innerHTML='<div class="timeline-empty">Khoảng lịch quá rộng. Kiểm tra ngày trong nguồn.</div>';return}
 const dates=Array.from({length:count},(_,i)=>new Date(ms(from)+i*day));
 const marker=(ms(state.data.cutoff)-ms(from))/day;
 $('timeline-window').textContent=dd(from)+' — '+dd(to);
 $('timeline').innerHTML=`<div class="timeline-inner"><div class="gantt-head"><div class="gantt-label">JOB / PIC</div><div class="gantt-days" style="grid-template-columns:repeat(${count},1fr)">${dates.map(d=>`<span class="gantt-day ${[0,6].includes(d.getUTCDay())?'weekend':''}">${d.getUTCDate()}</span>`).join('')}</div></div>${jobs.map(j=>{const offset=(ms(j.start)-ms(from))/day,duration=(ms(j.due)-ms(j.start))/day+1;return `<div class="gantt-row"><button class="gantt-label" data-job="${j.id}"><span class="job-id">${j.id}</span><small>${esc(j.pic||'Chưa có PIC')} · ${esc(statusInfo(j)[0])}</small></button><div class="gantt-track" style="--day-width:${100/count}%">${marker>=0&&marker<count?`<span class="gantt-marker" style="left:${(marker+.5)*100/count}%" title="Chốt ${dd(state.data.cutoff)}"></span>`:''}<button class="gantt-bar ${statusInfo(j)[1]}" data-job="${j.id}" style="left:${offset*100/count}%;width:${Math.max(.5,duration*100/count)}%" title="${j.id}: ${dd(j.start)}–${dd(j.due)}" aria-label="Xem lịch ${j.id}"></button></div></div>`}).join('')}</div>`;
 $('timeline').querySelectorAll('[data-job]').forEach(b=>b.addEventListener('click',()=>openJob(b.dataset.job)));
}
function reasons(j){const rs=[];if(isLate(j))rs.push('🔥 Quá hạn '+dd(j.due));if(isCustomer(j))rs.push(statusInfo(j)[0]);if(j.status==='Pending')rs.push('Tạm dừng');if(j.status==='Reconfirmation')rs.push('Cần kiểm tra lại');if(!j.account)rs.push('Chưa có PIC');if(j.estimate==null)rs.push('Estimate cần chốt');if(j.issues.length!==1)rs.push(j.issues.length?'Nhiều issue cùng ID':'Chưa khớp issue');return rs}
function renderAttention(){
 const jobs=scopeJobs();const counts=[['Quá hạn',jobs.filter(isLate).length,'late'],['Chờ khách',jobs.filter(isCustomer).length,'customer'],['Chưa có PIC',jobs.filter(j=>!j.account).length,'unassigned'],['Cần đối chiếu',jobs.filter(isUnmapped).length,'mapping']];
 $('attention-cards').innerHTML=counts.map(([title,count,filter])=>`<button class="attention-card" data-risk="${filter}"><span>${title}</span><strong>${count}</strong></button>`).join('');
 const attention=jobs.filter(j=>reasons(j).length).sort((a,b)=>Number(isLate(b))-Number(isLate(a))||a.id.localeCompare(b.id));
 $('attention-list').innerHTML=attention.length?attention.map(j=>`<button class="attention-row" data-job="${j.id}"><div><span class="job-id">${j.id}</span><p>${esc(reasons(j).join(' · '))}</p></div><span class="small-muted">${esc(j.pic||'Chưa có PIC')}</span><span class="row-action">↗</span></button>`).join(''):'<div class="empty-state"><h3>Không có mục cần xử lý</h3><p>Theo dữ liệu tại ngày chốt.</p></div>';
 $('attention-list').querySelectorAll('[data-job]').forEach(b=>b.addEventListener('click',()=>openJob(b.dataset.job)));
 $('attention-cards').querySelectorAll('[data-risk]').forEach(b=>b.addEventListener('click',()=>{const f=b.dataset.risk;if(f==='mapping'){const first=jobs.find(isUnmapped);if(first)openJob(first.id);else toast('Không có job cần đối chiếu.');return}state.page=1;state.status=['late','customer'].includes(f)?f:'';state.pic=f==='unassigned'?'unassigned':'';$('status').value=state.status;$('pic').value=state.pic;showView('jobs')}));
}
function renderSources(){
 const localTime=x=>{try{return new Intl.DateTimeFormat('vi-VN',{timeZone:'Asia/Ho_Chi_Minh',dateStyle:'short',timeStyle:'short'}).format(new Date(x))}catch{return '—'}};
 $('source-cards').innerHTML=state.data.sources.map((s,i)=>`<article class="panel source-card"><p class="eyebrow">NGUỒN ${String(i+1).padStart(2,'0')}</p><h3>${esc(s.label)}</h3><p>${esc(s.role)}</p><div class="source-meta"><span>Snapshot lưu ${esc(localTime(s.captured_at))}</span><a href="${esc(url(s.url))}" target="_blank" rel="noopener">Mở nguồn ↗</a></div></article>`).join('');
 $('limitations').innerHTML=state.data.limitations.map(x=>`<li>${esc(x)}</li>`).join('');
}
function renderManage(){
 const m=state.data.management;if(!m){$('manage-content').innerHTML='<div class="panel empty-state">Snapshot chưa có dữ liệu Manage.</div>';return}
 const s=m.scopes.find(s=>s.id===state.manageScope)||m.scopes[1],b=m.burndown,percent=x=>new Intl.NumberFormat('vi-VN',{maximumFractionDigits:2}).format(s.total?100*x/s.total:0)+'%';
 const canceled=s.status.Canceled||0,done=s.status.Done||0;
 $('crumb').textContent=s.label;
 const dist=(name,count,total)=>`<div class="distribution-row"><div><span>${esc(name)}</span><strong>${count}</strong></div><div class="distribution-track"><i style="width:${total?count*100/total:0}%"></i></div><small>${new Intl.NumberFormat('vi-VN',{maximumFractionDigits:1}).format(total?count*100/total:0)}%</small></div>`;
 const statuses=Object.entries(s.status).sort((a,b)=>b[1]-a[1]);
 const series=b.series||[],w=940,h=235,left=42,right=900,top=18,bottom=197,span=Date.parse(b.end)-Date.parse(b.start),max=Math.max(b.baseline,b.anchor_remaining||0,1);
 const x=d=>left+(Date.parse(d)-Date.parse(b.start))/span*(right-left),y=v=>bottom-v/max*(bottom-top);
 const line=series.map((p,i)=>(i?'L':'M')+x(p.date).toFixed(1)+','+y(p.plan).toFixed(1)).join(' ');
 const dots=series.filter(p=>p.actual!=null&&p.date<=b.report);
 const chart=`<svg class="burndown-chart" viewBox="0 0 ${w} ${h}" role="img" aria-label="Burndown toàn dự án: kế hoạch ${b.baseline} job, còn ${b.remaining} job tại ${dd(b.report)}">${[0,.25,.5,.75,1].map(f=>`<line x1="${left}" x2="${right}" y1="${y(max*f)}" y2="${y(max*f)}" stroke="#e8ede7"/><text x="30" y="${y(max*f)+4}" text-anchor="end">${Math.round(max*f)}</text>`).join('')}<path d="${line}" fill="none" stroke="#a7beb0" stroke-width="2"/>${dots.map(p=>`<circle cx="${x(p.date)}" cy="${y(p.actual)}" r="4.5" fill="#326d57"><title>${fullDate(p.date)}: còn ${p.actual} job</title></circle><text x="${x(p.date)+10}" y="${y(p.actual)+4}" class="point-label">${p.actual}</text>`).join('')}${Array.from({length:5},(_,i)=>new Date(Date.parse(b.start)+span*i/4).toISOString().slice(0,10)).map(d=>`<text x="${x(d)}" y="222" text-anchor="middle">${dd(d)}</text>`).join('')}</svg>`;
 $('manage-content').innerHTML=`<div class="manage-stats"><div class="panel manage-stat"><span>Tổng job · ${esc(s.label)}</span><strong>${s.total}</strong><small>Gồm ${canceled} Canceled</small></div><div class="panel manage-stat"><span>Done</span><strong>${done}<em>${percent(done)}</em></strong><small>Mẫu số ${s.total} job</small></div><div class="panel manage-stat"><span>Effective Done</span><strong>${s.effective_done}<em>${percent(s.effective_done)}</em></strong><small>Đã xử lý, gồm cả Canceled</small></div><div class="panel manage-stat"><span>Trong scope</span><strong>${s.total-canceled}</strong><small>Đã loại ${canceled} Canceled</small></div></div>
 <div class="source-grid"><div class="panel info-panel"><h3>Theo trạng thái <span class="small-muted">${statuses.length} loại có job</span></h3>${statuses.map(([name,count])=>dist(name,count,s.total)).join('')}</div><div class="panel info-panel"><h3>Theo PIC</h3>${s.pics.map(p=>dist(p.name,p.count,s.total)).join('')}<p class="section-note">Đếm job theo account; không phải tỷ lệ tải giờ.</p></div></div>
 <div class="metric-definition"><strong>Effective Done</strong> = ${esc(s.effective_statuses.join(' + '))}. Không phải số job khách đã chấp nhận.</div>
 <div class="panel info-panel"><div class="section-heading"><div><h3>Burndown toàn dự án</h3><p class="section-caption">Demo giả lập · mốc ${fullDate(b.report)}</p></div><span class="chart-legend"><i></i>Kế hoạch <i class="actual"></i>Giả lập</span></div><div class="burndown-numbers"><span>Mốc kế hoạch<strong>${b.baseline}</strong></span><span>Scope hiện tại<strong>${b.scope}</strong></span><span>Done<strong>${b.done}</strong></span><span>Còn lại<strong>${b.remaining}</strong></span><span>Chênh scope<strong>${b.scope_delta>0?'+':''}${b.scope_delta}</strong></span></div><div class="burndown-wrap">${chart}</div><p class="section-note">Kế hoạch giảm đều theo ngày lịch, ${fullDate(b.start)}–${fullDate(b.end)}. Các điểm hoàn thành là dữ liệu giả lập.</p>${b.invalid_done_dates?`<div class="detail-warning">${b.invalid_done_dates} Done có ngày chưa hợp lệ tại ngày chốt: ${esc(b.anomalies.map(a=>a.job+' ('+dd(a.date)+')').join(', '))}. Lịch sử thực tế còn thiếu điểm.</div>`:''}</div>
 <div class="section-heading"><div><h2>Đầu mối quản lý</h2><p class="section-caption">Tài liệu minh họa đi kèm trong gói offline.</p></div><a class="small-muted" href="${esc(url(m.url))}" target="_blank" rel="noopener">Mở Manage ↗</a></div><div class="resource-links">${m.links.map(l=>`<a href="${esc(url(l.url))}" target="_blank" rel="noopener"><span>${esc(l.label)}</span><span>↗</span></a>`).join('')}</div>`;
 document.querySelectorAll('[data-scope]').forEach(button=>button.classList.toggle('selected',Number(button.dataset.scope)===s.id));
}
function render(){
 if(!state.data)return;
 const titles={jobs:`Milestone ${state.ms}`,manage:'Quản lý dự án',timeline:'Lịch thực hiện',attention:'Cần xử lý',sources:'Nguồn dữ liệu'};
 $('page-title').textContent=titles[state.view];$('crumb').textContent=`Milestone ${state.ms}`;
 $('page-subtitle').textContent={jobs:'Theo dõi từng job, từ triển khai đến kiểm thử.',manage:'Status, PIC và phần việc còn lại.',timeline:'Kế hoạch WBS, theo từng job.',attention:'Thấy việc vướng. Biết chỗ cần xử lý.',sources:'Biết số liệu đến từ đâu.'}[state.view];
 document.querySelectorAll('.view').forEach(v=>v.hidden=v.id!==state.view+'-view');
 document.querySelectorAll('.nav-item').forEach(b=>{b.classList.toggle('active',b.dataset.view===state.view);b.setAttribute('aria-current',b.dataset.view===state.view?'page':'false')});
 renderStats();renderTable();$('stats').hidden=state.view==='manage';$('milestone').hidden=state.view==='manage';
 if(state.view==='manage')renderManage();
 if(state.view==='timeline')renderTimeline();if(state.view==='attention')renderAttention();if(state.view==='sources')renderSources();
}
function showView(view){state.view=view;history.replaceState(null,'','#'+view);render();window.scrollTo({top:0,behavior:'instant'})}
function clearFilters(){state.search='';state.status='';state.pic='';state.kind='';state.page=1;$('search').value='';$('status').value='';$('pic').value='';$('kind').value='';render()}
function openJob(id){
 const j=state.data.jobs.find(j=>j.id===id);if(!j)return;
 previousFocus=document.activeElement;const check=s=>`<div class="check-row"><span class="check ${s.done?'complete':''}" aria-label="${s.done?'Xong':'Chưa xong'}">✓</span><span class="check-label">${esc(s.label)}</span>${'estimate'in s?`<span class="hours">${hours(s.estimate)}</span>`:''}</div>`;
 const diffs=Object.entries(j.diff).filter(([,yes])=>yes).map(([k])=>({data:'Data',header:'Data + Header',db:'DB'}[k]));
 const sourceLink=url(j.source_url),evidence=url(j.evidence);
 $('drawer-content').innerHTML=`<div class="drawer-title-row"><h2 id="drawer-title">${j.id}</h2>${badge(j)}</div><p class="drawer-name">${esc(j.title)}</p><dl class="detail-meta"><div><dt>PIC · DANH SÁCH</dt><dd>${esc(j.pic||'Chưa có')} ${j.account?`<small class="small-muted">(${esc(j.account)})</small>`:''}</dd></div><div><dt>MILESTONE</dt><dd>M${j.milestone} · ${esc(j.client)}</dd></div><div><dt>KẾ HOẠCH · WBS</dt><dd>${j.deadline_verified?dd(j.start)+' — '+dd(j.due):'Chưa khớp lịch'}${isLate(j)?' 🔥':''}</dd></div><div><dt>HOÀN THÀNH · DANH SÁCH</dt><dd>${dd(j.completed_on)}</dd></div><div><dt>ESTIMATE · WBS</dt><dd>${hours(j.estimate)}</dd></div></dl>
 <section class="detail-section"><h3>DEV <span>${j.steps.filter(x=>x.done).length}/5 bước · ${hours(j.dev_estimate)}</span></h3>${j.steps.map(check).join('')}<p class="section-note">Tỷ lệ và checklist minh họa cho bài học; không phải quy định dự án thực.</p></section>
 <section class="detail-section"><h3>TEST <span>${j.tests.filter(x=>x.done).length}/3 bước · ${hours(j.test_estimate)}</span></h3>${j.tests.map(check).join('')}${j.evidence?`<a class="evidence-link" href="${esc(evidence||sourceLink)}" target="_blank" rel="noopener">Mở evidence ↗</a>`:''}${diffs.length?`<p class="section-note">Có khác biệt: ${esc(diffs.join(' · '))}. Xem evidence để đánh giá.</p>`:''}</section>
 <section class="detail-section"><h3>Backlog <span>Status tại lần xuất</span></h3>${j.issues.length?j.issues.map(i=>`<a class="issue-link" href="${esc(url(i.url))}" target="_blank" rel="noopener"><span>${esc(i.key)}</span><span class="small-muted">${esc(i.status)} ↗</span></a>`).join(''):'<p class="section-note">Chưa xác định issue tương ứng.</p>'}<p class="section-note">${isAccepted(j)?'Issue đã Closed trong snapshot. Ngày khách xác nhận chưa được đối chiếu.':'Xong nội bộ không thay cho xác nhận chấp nhận của khách.'}</p></section>
 ${j.note?`<section class="detail-section"><h3>Ghi chú từ nguồn</h3><div class="detail-note">${esc(j.note)}</div></section>`:''}
 ${isUnmapped(j)?`<div class="detail-warning">${esc(reasons(j).filter(r=>r.includes('Estimate')||r.includes('issue')).join(' · ')||'Loại chương trình cần đối chiếu.')}</div>`:''}
 <div class="detail-links"><a href="${esc(sourceLink)}" target="_blank" rel="noopener">Dòng ${j.source_row} trong danh sách ↗</a>${j.wbs.length?`<a href="demo-reference.html#wbs" target="_blank" rel="noopener">Internal WBS ↗</a>`:''}</div>`;
 $('drawer-layer').hidden=false;document.body.style.overflow='hidden';$('close-drawer').focus();
}
function closeDrawer(){$('drawer-layer').hidden=true;document.body.style.overflow='';previousFocus?.focus()}
function exportCSV(){
 const data=filteredJobs();const fields=[['Job ID','Tên chương trình','Loại','Rank','Milestone','PIC','Trạng thái','Bắt đầu WBS','Hạn WBS','Hoàn thành thực tế','Estimate (h)','DEV (h)','TEST (h)','Backlog']];
 for(const j of data)fields.push([j.id,j.title,j.kind,j.rank,'M'+j.milestone,j.pic,statusInfo(j)[0],j.start||'',j.due||'',j.completed_on||'',j.estimate??'',j.dev_estimate??'',j.test_estimate??'',j.issues.map(i=>i.key).join('; ')]);
 const cell=x=>'"'+String(x??'').replace(/^[=+@-]/,"'$&").replace(/"/g,'""')+'"';
 const blob=new Blob(['\ufeff'+fields.map(r=>r.map(cell).join(',')).join('\r\n')],{type:'text/csv;charset=utf-8'}),a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=`DEMO_M${state.ms}_${state.data.cutoff}.csv`;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),500);toast(`Đã xuất ${data.length} job theo bộ lọc.`);
}
document.querySelectorAll('[data-view]').forEach(b=>b.addEventListener('click',()=>showView(b.dataset.view)));
document.querySelector('.brand').addEventListener('click',e=>{e.preventDefault();showView('jobs')});
document.querySelectorAll('[data-scope]').forEach(b=>b.addEventListener('click',()=>{state.manageScope=Number(b.dataset.scope);renderManage()}));
$('milestone').addEventListener('change',e=>{state.ms=Number(e.target.value);state.page=1;render()});
$('search').addEventListener('input',e=>{state.search=e.target.value;state.page=1;renderTable()});
for(const k of ['status','pic','kind'])$(k).addEventListener('change',e=>{state[k]=e.target.value;state.page=1;renderStats();renderTable()});
for(const id of ['clear-filters','reset-empty'])$(id).addEventListener('click',clearFilters);
$('prev').addEventListener('click',()=>{state.page--;renderTable()});$('next').addEventListener('click',()=>{state.page++;renderTable()});
$('show-sources').addEventListener('click',()=>showView('sources'));
$('export').addEventListener('click',exportCSV);
$('close-drawer').addEventListener('click',closeDrawer);$('drawer-backdrop').addEventListener('click',closeDrawer);
document.addEventListener('keydown',e=>{
 if(e.key==='Escape'&&!$('drawer-layer').hidden)closeDrawer();
 if(e.key==='/'&&!['INPUT','TEXTAREA','SELECT'].includes(document.activeElement.tagName)&&$('drawer-layer').hidden){e.preventDefault();showView('jobs');$('search').focus()}
 if(e.key==='Tab'&&!$('drawer-layer').hidden){const items=[...document.querySelectorAll('.drawer button,.drawer a[href]')].filter(e=>e.offsetParent!==null);if(!items.length)return;if(e.shiftKey&&document.activeElement===items[0]){e.preventDefault();items.at(-1).focus()}else if(!e.shiftKey&&document.activeElement===items.at(-1)){e.preventDefault();items[0].focus()}}
});
$('import-json').addEventListener('click',()=>$('json-file').click());
$('json-file').addEventListener('change',async e=>{const f=e.target.files[0];if(!f)return;try{if(f.size>5e6)throw Error('Snapshot quá lớn. Giới hạn 5MB.');const data=validateData(JSON.parse(await f.text()));setData(data);toast('Đã nạp snapshot trong phiên này.')}catch(err){toast(err.message||'Không đọc được snapshot.')}e.target.value=''});
function resetDemo(){closeDrawer();state.ms=2;state.manageScope=2;state.view='jobs';$('milestone').value='2';state.data=null;state.search='';state.status='';state.pic='';state.kind='';for(const k of ['search','status','pic','kind'])$(k).value='';setData(structuredClone(window.DEMO_DATA));toast('Đã khôi phục dữ liệu giả lập ban đầu.');}
$('refresh').addEventListener('click',resetDemo);
$('retry-load').addEventListener('click',()=>location.reload());
try{const hash=location.hash.slice(1);if(['jobs','manage','timeline','attention','sources'].includes(hash))state.view=hash;setData(structuredClone(window.DEMO_DATA));}catch(e){$('loading').hidden=true;$('error').hidden=false;$('error-message').textContent=e.message;}
