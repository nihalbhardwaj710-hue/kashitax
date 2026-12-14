(function(){
  var KU=window.KU||{},PHONE=KU.phone||'918317004490';
  var D=document,H=D.documentElement;
  function L(){return H.lang==='hi'?'hi':'en'}
  function T(en,hi){return L()==='hi'?hi:en}
  var esc=function(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})};
  function wa(text){return 'https://wa.me/'+PHONE+'?text='+encodeURIComponent(text)}
  function both(en,hi){return '<span class="en">'+en+'</span><span class="hi">'+hi+'</span>'}

  /* language */
  var rerender=[];
  function setLang(l){H.lang=l;try{localStorage.setItem('kt_lang',l)}catch(e){}apply()}
  function apply(){
    D.querySelectorAll('.lang button').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-lang')===L())});
    D.querySelectorAll('[data-ph-en]').forEach(function(i){i.placeholder=i.getAttribute('data-ph-'+L())});
    D.querySelectorAll('[data-wa-generic]').forEach(function(a){a.href=wa(T('Hello Kashi Universe, I need help with a service.','नमस्ते Kashi Universe, मुझे एक काम करवाना है।'));a.target='_blank';a.rel='noopener'});
    rerender.forEach(function(f){f()});
  }
  D.querySelectorAll('.lang button').forEach(function(b){b.onclick=function(){setLang(b.getAttribute('data-lang'))}});
  D.querySelectorAll('[data-year]').forEach(function(e){e.textContent=new Date().getFullYear()});

  /* dropdown menus */
  var dds=D.querySelectorAll('.nav .dd');
  function closeAll(except){dds.forEach(function(d){if(d!==except){d.classList.remove('open');d.querySelector('button').setAttribute('aria-expanded','false')}})}
  dds.forEach(function(d){
    var b=d.querySelector('button'),tm;
    b.onclick=function(e){e.stopPropagation();var o=!d.classList.contains('open');closeAll(d);d.classList.toggle('open',o);b.setAttribute('aria-expanded',o)};
    d.addEventListener('mouseenter',function(){if(matchMedia('(hover:hover)').matches){clearTimeout(tm);closeAll(d);d.classList.add('open');b.setAttribute('aria-expanded','true')}});
    d.addEventListener('mouseleave',function(){if(matchMedia('(hover:hover)').matches){tm=setTimeout(function(){d.classList.remove('open');b.setAttribute('aria-expanded','false')},160)}});
  });
  D.addEventListener('click',function(){closeAll()});
  D.addEventListener('keydown',function(e){if(e.key==='Escape'){closeAll();closeDrawer()}});

  /* drawer */
  var dr=D.getElementById('drawer'),ob=D.querySelector('[data-open-drawer]');
  function closeDrawer(){if(dr&&dr.classList.contains('show')){dr.classList.remove('show');D.body.style.overflow='';ob&&ob.setAttribute('aria-expanded','false')}}
  if(ob)ob.onclick=function(){dr.classList.add('show');D.body.style.overflow='hidden';ob.setAttribute('aria-expanded','true');dr.querySelector('.close').focus()};
  D.querySelectorAll('[data-close-drawer]').forEach(function(b){b.onclick=closeDrawer});
  if(dr)dr.querySelectorAll('a').forEach(function(a){a.addEventListener('click',closeDrawer)});

  /* service tabs */
  var tabs=D.querySelectorAll('[role=tab]');
  tabs.forEach(function(tb,i){tb.onclick=function(){tabs.forEach(function(x){x.setAttribute('aria-selected','false');D.getElementById(x.getAttribute('aria-controls')).hidden=true});tb.setAttribute('aria-selected','true');D.getElementById(tb.getAttribute('aria-controls')).hidden=false};
    tb.onkeydown=function(e){var n=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(n){var j=(i+n+tabs.length)%tabs.length;tabs[j].focus();tabs[j].click()}}});

  /* lead forms -> request in the Kashi Universe app (admin gets a notification); WhatsApp if that fails */
  // On the live site go through our own /sb path (works where mobile networks block supabase.co); direct as backup.
  var SB_DIRECT='https://cseihjydtgbkqjfghmew.supabase.co',SB=/(^|\.)pages\.dev$|kashi/i.test(location.hostname)&&!/^(localhost|127\.)/.test(location.hostname)?location.origin+'/sb':SB_DIRECT,SK='sb_publishable_D9F3AH6E2nEXbjCgzIOwuA_gSWTiGXv';
  function sbFetch(path,opt){return fetch(SB+path,opt).then(function(r){if(r.status>=500&&SB!==SB_DIRECT)throw 0;return r}).catch(function(){return SB===SB_DIRECT?Promise.reject(0):fetch(SB_DIRECT+path,opt)})}
  function guestToken(name,phone){
    try{var c=JSON.parse(sessionStorage.getItem('ku_guest')||'null');if(c&&c.exp>Date.now()+60000)return Promise.resolve(c.tok)}catch(e){}
    return sbFetch('/auth/v1/signup',{method:'POST',headers:{apikey:SK,'Content-Type':'application/json'},body:JSON.stringify({data:{full_name:name}})})
      .then(function(r){return r.json()}).then(function(d){if(!d.access_token)throw 0;try{sessionStorage.setItem('ku_guest',JSON.stringify({tok:d.access_token,exp:Date.now()+(d.expires_in||3600)*1000}))}catch(e){}return d.access_token});
  }
  function sendLead(name,phone,svc){
    return guestToken(name,phone).then(function(tok){
      return sbFetch('/rest/v1/requests?select=request_no',{method:'POST',headers:{apikey:SK,Authorization:'Bearer '+tok,'Content-Type':'application/json',Prefer:'return=representation'},
        body:JSON.stringify({kind:'callback',service_name:('Call back: '+svc+' (website)').slice(0,100),contact_name:name.slice(0,80),contact_phone:'+91'+phone,customer_note:('Sent from website: '+location.pathname).slice(0,300),details:{source:'website',page:location.pathname.slice(0,100)}})});
    }).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(rows){return rows&&rows[0]&&rows[0].request_no});
  }
  D.querySelectorAll('form[data-lead]').forEach(function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var n=f.elements.name,m=f.elements.mobile,s=f.elements.service,ok=true,btn=f.querySelector('button[type=submit]'),done=f.querySelector('.done');
      var mob=(m.value||'').replace(/\D/g,'').replace(/^(91|0)(?=\d{10}$)/,'');
      n.parentNode.classList.toggle('err',!n.value.trim());if(!n.value.trim())ok=false;
      m.parentNode.classList.toggle('err',!/^[6-9]\d{9}$/.test(mob));if(!/^[6-9]\d{9}$/.test(mob))ok=false;
      if(!ok){(f.querySelector('.err input')||n).focus();return}
      var sv=s&&s.value&&KU.services[s.value]?KU.services[s.value]:(s&&s.value&&s.value.charAt(0)==='@'?s.value.slice(1).split('|'):null);
      var svEn=sv?sv[0]:'General help',svT=sv?(L()==='hi'?sv[1]:sv[0]):T('a service','एक सेवा');
      btn.disabled=true;var old=btn.innerHTML;btn.innerHTML=T('Sending…','भेजा जा रहा है…');
      sendLead(n.value.trim(),mob,svEn).then(function(no){
        f.querySelectorAll('.field,button[type=submit]').forEach(function(x){x.hidden=true});
        done.hidden=false;
        done.innerHTML='<b>'+T('Request sent'+(no?' · KT-'+no:''),'अनुरोध भेज दिया'+(no?' · KT-'+no:''))+'</b>'+T('Our team will call you on '+mob+' within 2 hours (9 AM to 9 PM).','हमारी टीम 2 घंटे में '+mob+' पर कॉल करेगी (सुबह 9 से रात 9)।');
        done.focus&&done.setAttribute('tabindex','-1');done.focus();
      }).catch(function(){
        btn.disabled=false;btn.innerHTML=old;
        var msg=T('Hello Kashi Universe, I need help with: '+svT+'.\nName: '+n.value.trim()+'\nMobile: '+mob+'\nPlease call me back.','नमस्ते Kashi Universe, मुझे यह काम करवाना है: '+svT+'।\nनाम: '+n.value.trim()+'\nमोबाइल: '+mob+'\nकृपया मुझे कॉल करें।');
        window.open(wa(msg),'_blank','noopener');
      });
    });
    f.querySelectorAll('input').forEach(function(i){i.addEventListener('input',function(){i.parentNode.classList.remove('err')})});
  });

  /* catalogue: request dialog, search, expand */
  var rq=D.getElementById('rq');
  D.querySelectorAll('[data-req]').forEach(function(b){b.onclick=function(){
    var en=b.getAttribute('data-req'),hi=b.getAttribute('data-req-hi'),f=rq.querySelector('form');
    rq.querySelector('[data-rq-title]').textContent=T(en,hi);f.elements.service.value='@'+en+'|'+hi;
    f.querySelectorAll('.field,button[type=submit]').forEach(function(x){x.hidden=false});var d=f.querySelector('.done');d.hidden=true;
    var sb=f.querySelector('button[type=submit]');sb.disabled=false;rq.showModal();f.elements.name.focus()}});
  D.querySelectorAll('[data-close-rq]').forEach(function(b){b.onclick=function(){rq.close()}});
  if(rq)rq.addEventListener('click',function(e){if(e.target===rq)rq.close()});
  D.querySelectorAll('.ci>button').forEach(function(b){b.onclick=function(){var o=b.parentNode.classList.toggle('open');b.setAttribute('aria-expanded',o)}});
  var cs=D.getElementById('catSearch');
  function catFilter(){var q=(cs.value||'').toLowerCase().trim(),n=0;
    D.querySelectorAll('.ci').forEach(function(r){var m=!q||r.getAttribute('data-name').indexOf(q)>=0;r.hidden=!m;if(m)n++});
    D.querySelectorAll('section.cat').forEach(function(sec){sec.hidden=!sec.querySelector('.ci:not([hidden])')});
    D.getElementById('catCount').textContent=T(n+' services',n+' सेवाएँ')}
  if(cs){cs.oninput=catFilter;rerender.push(catFilter);try{var q0=new URLSearchParams(location.search).get('q');if(q0){cs.value=q0;catFilter()}}catch(e){}}

  /* team profile */
  var pm=D.getElementById('pm'),team=window.KU_TEAM||{};
  function profile(id){
    var p=team[id];if(!p||!pm)return;
    var row=function(lbl,v){return v?'<div><dt>'+both(lbl[0],lbl[1])+'</dt><dd>'+both(esc(v[0]),esc(v[1]))+'</dd></div>':''};
    var mail='<a href="mailto:kashitaxservices@gmail.com">kashitaxservices@gmail.com</a>';
    var c=p.contact?'<div><dt>'+both('Contact','संपर्क')+'</dt><dd><a href="tel:+'+PHONE+'">+91 83170 04490</a><br>'+mail+'</dd></div>':
      '<div><dt>'+both('Email','ईमेल')+'</dt><dd>'+mail+'</dd></div>';
    var acts=p.contact?'<a class="btn b-green" target="_blank" rel="noopener" href="'+wa(T('Hello Nihal, I need help with a service at Kashi Universe.','नमस्ते निहाल जी, मुझे Kashi Universe में एक काम करवाना है।'))+'">WhatsApp</a><a class="btn b-line" href="tel:+'+PHONE+'">'+both('Call','कॉल करें')+'</a>':
      '<a class="btn b-line" style="grid-column:1/-1" href="mailto:kashitaxservices@gmail.com?subject='+encodeURIComponent('For '+p.name)+'">'+both('Send an email','ईमेल भेजें')+'</a>';
    pm.querySelector('[data-pm-body]').innerHTML='<div class="who"><img src="/img/'+p.img+'" alt="" width="84" height="84"><div><h3>'+esc(p.name)+'</h3><div class="role">'+both(esc(p.role[0]),esc(p.role[1]))+'</div></div></div>'+
      '<dl>'+row(['Work','काम'],p.work)+row(['Education','शिक्षा'],p.edu)+row(['Experience','अनुभव'],p.exp)+c+'</dl><div class="acts">'+acts+'</div>';
    pm.showModal();
  }
  D.querySelectorAll('[data-person]').forEach(function(b){b.onclick=function(){profile(b.getAttribute('data-person'))}});
  D.querySelectorAll('[data-close-pm]').forEach(function(b){b.onclick=function(){pm.close()}});
  if(pm)pm.addEventListener('click',function(e){if(e.target===pm)pm.close()});

  /* live forms data */
  var KEY=SK;
  var today=Math.floor((Date.now()+5.5*3600e3)/86400000);
  function days(d){var m=/^(\d{4})-(\d{2})-(\d{2})/.exec(d||'');return m?Math.floor(Date.UTC(+m[1],+m[2]-1,+m[3])/86400000)-today:null}
  var MON={en:['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],hi:['जनवरी','फ़रवरी','मार्च','अप्रैल','मई','जून','जुलाई','अगस्त','सितंबर','अक्टूबर','नवंबर','दिसंबर']};
  function fmt(d){var m=/^(\d{4})-(\d{2})-(\d{2})/.exec(d||'');return m?(+m[3])+' '+MON[L()][+m[2]-1]+' '+m[1]:''}
  function tag(d){var n=days(d);if(n===null)return '';var c=n<=3?'red':n<=10?'amber':'green';return '<span class="tag '+c+'">'+(n===0?T('Last date today','आज आख़िरी तारीख़'):n===1?T('Last date tomorrow','कल आख़िरी तारीख़'):T(n+' days left',n+' दिन बाकी'))+'</span>'}
  function get(p,tries){tries=tries==null?2:tries;var c=new AbortController();var t=setTimeout(function(){c.abort()},15000);return sbFetch('/rest/v1/'+p,{headers:{apikey:KEY,Authorization:'Bearer '+KEY},signal:c.signal}).then(function(r){clearTimeout(t);if(!r.ok)throw 0;return r.json()}).catch(function(e){clearTimeout(t);if(tries>1)return new Promise(function(res){setTimeout(res,1200)}).then(function(){return get(p,tries-1)});throw e})}
  var CH='<svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>';
  function rows(list,title){if(!list||!list.length)return '';return '<div class="box"><h4>'+esc(title)+'</h4>'+list.map(function(r){return '<div><span>'+esc(r.k)+'</span><b>'+esc(r.v)+'</b></div>'}).join('')+'</div>'}
  function sortDays(a,b){return (days(a.last_date)==null?999:days(a.last_date))-(days(b.last_date)==null?999:days(b.last_date))}
  var isUP=/^(UP|UPSSSC|UPPSC|UPPRPB|UPSESSB|UPTET|UPESSC)\b|Uttar Pradesh|\bUP\b/i;
  function wire(el){el.querySelectorAll('.job>button').forEach(function(b){b.onclick=function(){var o=b.parentNode.classList.toggle('open');b.setAttribute('aria-expanded',o)}})}
  function jobCard(j){
    var info=[];if(j.age)info.push({k:T('Age limit','आयु सीमा'),v:j.age});if(j.posts)info.push({k:T('Total posts','कुल पद'),v:j.posts});(j.info||[]).forEach(function(r){info.push(r)});
    return '<div class="job"><button aria-expanded="false"><div><div class="t">'+esc(j.name)+'</div><div class="m">'+esc(j.tag||T('Last date ','आख़िरी तारीख़ ')+fmt(j.last_date))+'</div></div><span class="r">'+tag(j.last_date)+CH+'</span></button><div class="body">'+
      '<div class="ours"><p>'+T('We will fill this form for you. <b>Service charge from ₹199</b>, paid after the form is filled. Exam fee is extra.','यह फ़ॉर्म हम भर देंगे। <b>सर्विस चार्ज ₹199 से</b>, फ़ॉर्म भरने के बाद। परीक्षा शुल्क अलग।')+'</p><a class="btn b-green full" target="_blank" rel="noopener" href="'+wa(T('Hello Kashi Universe, I want to apply for "'+j.name+'". Please fill my form.','नमस्ते Kashi Universe, मुझे "'+j.name+'" का फ़ॉर्म भरवाना है।'))+'">'+T('Get it filled on WhatsApp','WhatsApp पर फ़ॉर्म भरवाएँ')+'</a></div>'+
      rows(j.dates,T('Important Dates','महत्वपूर्ण तिथियाँ'))+rows(j.fees,T('Application Fee','आवेदन शुल्क'))+rows(info,T('Details','विवरण'))+(j.docs&&j.docs.length?rows(j.docs.map(function(d){return{k:d,v:''}}),T('Documents Required','ज़रूरी दस्तावेज़')):'')+
      (j.url?'<div class="self">'+T('Want to apply yourself? Read the details above, then apply on the official website.','ख़ुद भरना है? ऊपर की जानकारी पढ़कर आधिकारिक वेबसाइट पर आवेदन करें।')+'<a class="btn b-line" target="_blank" rel="noopener" href="'+esc(j.url)+'">'+T('Open official website','आधिकारिक वेबसाइट खोलें')+'</a></div>':'')+'</div></div>'}

  var jl=D.getElementById('jobList');
  if(jl||D.querySelector('[data-open-count]')){
    var all=null,failed=false,limit=jl&&+jl.getAttribute('data-limit')||0,shown=12,search=D.getElementById('jobSearch'),more=D.getElementById('moreJobs');
    var draw=function(){
      if(!jl)return;
      if(failed){jl.innerHTML='<div class="empty">'+T('The list could not load. Refresh the page, or send the form name on WhatsApp.','सूची लोड नहीं हुई। पेज रिफ़्रेश करें, या WhatsApp पर फ़ॉर्म का नाम भेजें।')+'</div>';return}
      if(!all)return;
      var q=search?(search.value||'').toLowerCase().trim():'';
      var l=limit?all.slice().sort(sortDays).slice(0,limit):all.filter(function(j){return !q||j.name.toLowerCase().indexOf(q)>=0});
      jl.innerHTML=l.length?(limit?l:l.slice(0,q?80:shown)).map(jobCard).join(''):'<div class="empty">'+T('This form is not on our list. Send its name on WhatsApp and we will check.','यह फ़ॉर्म सूची में नहीं है। WhatsApp पर नाम भेजें, हम बता देंगे।')+'</div>';
      wire(jl);
      var cnt=D.getElementById('jobCount');if(cnt)cnt.textContent=T(l.length+' forms open',l.length+' फ़ॉर्म खुले');
      if(more)more.hidden=!!q||l.length<=shown;
      if(!limit&&location.hash&&location.hash.length>1&&location.hash!=='#scholarship'){}
    };
    rerender.push(draw);
    if(search)search.oninput=draw;if(more)more.onclick=function(){shown=999;draw()};
    Promise.all([get('trending_jobs?select=name,official_url,last_date&active=eq.true'),get('job_details?select=*').catch(function(){return[]}),get('job_posts?select=name,tag,last_date,official_url,dates,fees,age,posts,docs').catch(function(){return[]})]).then(function(r){
      var det={};r[1].forEach(function(d){det[d.name_key]=d});var by={};
      r[0].forEach(function(t){var d=det[t.name.toLowerCase()]||{};by[t.name.toLowerCase()]={name:t.name,url:t.official_url,last_date:t.last_date,tag:d.tag,dates:d.dates,fees:d.fees,age:d.age,posts:d.posts,info:d.info,docs:d.docs}});
      r[2].forEach(function(p){by[p.name.toLowerCase()]={name:p.name,url:p.official_url,last_date:p.last_date,tag:p.tag,dates:p.dates,fees:p.fees,age:p.age,posts:p.posts,docs:p.docs}});
      all=Object.keys(by).map(function(k){return by[k]}).filter(function(j){var n=days(j.last_date);return n===null||n>=0});
      all.sort(function(a,b){var ua=isUP.test(a.name)?0:1,ub=isUP.test(b.name)?0:1;if(ua!==ub)return ua-ub;return sortDays(a,b)});
      D.querySelectorAll('[data-open-count]').forEach(function(e){e.textContent=all.length});
      draw();
    }).catch(function(){failed=true;draw()});
  }

  var sl=D.getElementById('schList');
  if(sl){
    var sch=null,sfail=false;
    var drawS=function(){
      if(sfail){sl.innerHTML='<div class="empty">'+T('The list could not load. Please refresh the page.','सूची लोड नहीं हुई। कृपया पेज रिफ़्रेश करें।')+'</div>';return}
      if(!sch)return;
      var list=function(v){return Array.isArray(v)?v:(v?String(v).split('\n'):[])};
      sl.innerHTML=sch.length?sch.map(function(s){
        var top=[];if(s.opens)top.push({k:T('Form opens','फ़ॉर्म शुरू'),v:fmt(s.opens)});top.push({k:T('Last date','आख़िरी तारीख़'),v:s.last_date?fmt(s.last_date):T('Not announced yet','अभी घोषित नहीं')});if(s.amount)top.push({k:T('Amount','राशि'),v:s.amount});if(s.provider)top.push({k:T('Provided by','देने वाली संस्था'),v:s.provider});
        return '<div class="job"><button aria-expanded="false"><div><div class="t">'+esc(s.name)+'</div><div class="m">'+esc(s.who||s.provider||'')+'</div></div><span class="r">'+(s.last_date?tag(s.last_date):'<span class="tag amber">'+T('Check date','तारीख़ देखें')+'</span>')+CH+'</span></button><div class="body">'+
        '<div class="ours"><p>'+T('We will fill this form for you. <b>Service charge from ₹199</b>, paid after the work.','यह फ़ॉर्म हम भर देंगे। <b>सर्विस चार्ज ₹199 से</b>, काम होने के बाद।')+'</p><a class="btn b-green full" target="_blank" rel="noopener" href="'+wa(T('Hello Kashi Universe, I want to apply for the "'+s.name+'" scholarship.','नमस्ते Kashi Universe, मुझे "'+s.name+'" छात्रवृत्ति का फ़ॉर्म भरवाना है।'))+'">'+T('Get it filled on WhatsApp','WhatsApp पर फ़ॉर्म भरवाएँ')+'</a></div>'+
        rows(top,T('Dates and amount','तारीख़ और राशि'))+(list(s.eligibility).length?rows(list(s.eligibility).map(function(x){return{k:x,v:''}}),T('Who can apply','कौन आवेदन कर सकता है')):'')+
        (list(s.docs).length?rows(list(s.docs).map(function(x){return{k:x,v:''}}),T('Documents Required','ज़रूरी दस्तावेज़')):'')+(s.note?'<p class="self">'+esc(s.note)+'</p>':'')+
        (s.official_url?'<div class="self">'+T('Want to apply yourself?','ख़ुद भरना है?')+'<a class="btn b-line" target="_blank" rel="noopener" href="'+esc(s.official_url)+'">'+T('Open official website','आधिकारिक वेबसाइट खोलें')+'</a></div>':'')+'</div></div>'}).join(''):'<div class="empty">'+T('No scholarship is open right now. New ones will appear here.','अभी कोई छात्रवृत्ति खुली नहीं है। नई आते ही यहाँ दिखेगी।')+'</div>';
      wire(sl);
    };
    rerender.push(drawS);
    get('scholarships?select=*&order=popular.desc').then(function(l){sch=l.filter(function(s){var n=days(s.last_date);return n===null||n>=0});drawS()}).catch(function(){sfail=true;drawS()});
  }

  /* footer groups: open on wide screens, tap-to-open on phones */
  var wide=matchMedia('(min-width:641px)');
  function fcols(){D.querySelectorAll('details.fcol').forEach(function(d){d.open=wide.matches})}
  fcols();if(wide.addEventListener)wide.addEventListener('change',fcols);

  /* floating WhatsApp button steps aside while a request form is on screen */
  var fl=D.querySelector('.wa-float');
  if(fl&&'IntersectionObserver' in window){var seen=new Set();
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)seen.add(e.target);else seen.delete(e.target)});fl.classList.toggle('away',seen.size>0)},{threshold:0.15});
    D.querySelectorAll('form[data-lead],.apply,.quick').forEach(function(f){io.observe(f)});}


  // Visitor count: FingerprintJS v5 (MIT, self-hosted /fp.min.js) gives a browser id; we send it once a day.
  // Only the id, the page and the day are stored. Not on localhost.
  (function(){
    if(/^(localhost|127\.)/.test(location.hostname)||navigator.webdriver)return;
    var day=new Date(Date.now()+19800000).toISOString().slice(0,10),k='kt_seen_'+location.pathname;
    try{if(localStorage.getItem(k)===day)return}catch(e){}
    function go(){var s=D.createElement('script');s.src='/fp.min.js?v=530';s.async=true;s.onload=function(){
      window.FingerprintJS.load().then(function(a){return a.get()}).then(function(r){
        return sbFetch('/rest/v1/rpc/track_visit',{method:'POST',headers:{apikey:SK,Authorization:'Bearer '+SK,'Content-Type':'application/json'},body:JSON.stringify({p_visitor:r.visitorId,p_path:location.pathname})})
      }).then(function(){try{localStorage.setItem(k,day)}catch(e){}}).catch(function(){})};D.head.appendChild(s)}
    if('requestIdleCallback' in window)requestIdleCallback(go,{timeout:4000});else setTimeout(go,2500);
  })();
  apply();
})();
