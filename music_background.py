"""Interactive pastel background for Streamlit. No external assets."""
import inspect
import random
import streamlit as st


def music_background():
    css = '''<style>
    .stApp {background:linear-gradient(120deg,#fff,#f5eaff,#e8f7ff,#fff0f5);background-size:300% 300%;animation:musicTint 24s ease infinite;isolation:isolate;}
    @keyframes musicTint {0%,100%{background-position:0% 50%}50%{background-position:100% 50%}}
    [data-testid="stMain"],[data-testid="stHeader"]{background:transparent;}
    #music-live-canvas {position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:0;}
    [data-testid="stMain"]{position:relative;z-index:1;}
    [data-testid="stMainBlockContainer"]{position:relative;z-index:1;}
    [data-testid="stSidebar"],[data-testid="stHeader"]{z-index:2;}
    #music-css-fallback{position:fixed;inset:0;pointer-events:none;z-index:0;overflow:hidden;}
    #music-css-fallback span{position:absolute;bottom:-60px;animation:musicRise var(--duration) linear infinite;animation-delay:var(--delay);opacity:.65;}
    @keyframes musicRise{from{transform:translateY(0) rotate(0deg)}to{transform:translateY(-125vh) rotate(360deg)}}
    .music-css-bars{position:absolute;bottom:0;left:0;right:0;display:flex;align-items:flex-end;gap:4px;opacity:.38;}
    .music-css-bars i{flex:1;transform-origin:bottom;animation:musicPulse var(--duration) ease-in-out infinite alternate;animation-delay:var(--delay);border-radius:5px 5px 0 0;}
    @keyframes musicPulse{from{transform:scaleY(.15)}to{transform:scaleY(1)}}
    @media(prefers-reduced-motion:reduce){#music-css-fallback{display:none}}
    .stButton>button{border-radius:14px;transition:transform .2s,box-shadow .2s;}
    .stButton>button:not(:disabled):hover{transform:translateY(-2px);box-shadow:0 8px 24px #a78bfa55;}
    [data-testid="stImage"] img{border-radius:12px;transition:transform .25s;}
    [data-testid="stImage"] img:hover{transform:scale(1.04);}
    @media(prefers-reduced-motion:reduce){.stApp{animation:none}#music-live-canvas{display:none}}
    </style>'''
    rng = random.Random(42)
    palette = ["#a78bfa", "#f472b6", "#38bdf8", "#2dd4bf", "#fb923c"]
    notes = "".join(f'<span style="left:{rng.randrange(95)}%;font-size:{rng.randrange(22,50)}px;color:{rng.choice(palette)};--duration:{rng.randrange(10,23)}s;--delay:-{rng.randrange(23)}s">{rng.choice(["♪","♫","♬","♩","🎧","🎸","💿"])}</span>' for _ in range(35))
    bars = "".join(f'<i style="height:{rng.randrange(25,120)}px;background:{rng.choice(palette)};--duration:{rng.uniform(.5,1.8):.2f}s;--delay:-{rng.random():.2f}s"></i>' for _ in range(65))
    st.html(css + '<div id="music-css-fallback" aria-hidden="true">' + notes + '<div class="music-css-bars">' + bars + '</div></div>')
    if 'unsafe_allow_javascript' not in inspect.signature(st.html).parameters:
        st.caption('Upgrade Streamlit to enable interactive music effects.')
        return
    st.html(r'''<div id="music-live-anchor" style="height:0" aria-hidden="true"></div><script>
    (()=>{
    if(window.__musicSceneCleanup) window.__musicSceneCleanup();
    const app=document.querySelector('[data-testid="stMain"]') || document.querySelector('.stApp'); if(!app)return;
    const canvas=document.createElement('canvas'); canvas.id='music-live-canvas'; canvas.setAttribute('aria-hidden','true'); app.prepend(canvas); canvas.style.zIndex="0";
    const ctx=canvas.getContext('2d'); if(!ctx){canvas.remove();return;}
    const reduced=matchMedia('(prefers-reduced-motion: reduce)');
    const colors=['#a78bfa','#f472b6','#38bdf8','#2dd4bf','#fb923c'];
    const symbols=['♪','♫','♬','♩','🎧','🎤','🎸'];
    let w,h,frame=0,last=0,t=0,particles=[],ripples=[],mouse={x:-9999,y:-9999};
    function resize(){w=innerWidth;h=innerHeight;const d=Math.min(devicePixelRatio||1,2);canvas.width=w*d;canvas.height=h*d;ctx.setTransform(d,0,0,d,0,0);particles=Array.from({length:w<700?32:76},(_,i)=>({x:Math.random()*w,y:Math.random()*h,vx:(Math.random()-.5)*25,vy:-10-Math.random()*28,r:2+Math.random()*4,s:18+Math.random()*23,n:i%4===0?symbols[i%symbols.length]:null,c:colors[i%5]}));}
    function move(e){mouse.x=e.clientX;mouse.y=e.clientY;}
    function leave(){mouse.x=mouse.y=-9999;}
    function click(e){if(!reduced.matches){ripples.push({x:e.clientX,y:e.clientY,age:0});if(ripples.length>12)ripples.shift();}}
    function record(x,y,r,angle,color){ctx.save();ctx.translate(x,y);ctx.rotate(angle);ctx.globalAlpha=.45;ctx.fillStyle=color;ctx.beginPath();ctx.arc(0,0,r,0,Math.PI*2);ctx.fill();ctx.strokeStyle='#7561a9';for(let k=.4;k<1;k+=.12){ctx.beginPath();ctx.arc(0,0,r*k,0,7);ctx.stroke();}ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(0,0,r*.32,0,7);ctx.fill();ctx.fillStyle='#8b5cf6';ctx.font='22px sans-serif';ctx.textAlign='center';ctx.fillText('♫',0,7);ctx.restore();}
    function draw(now){if(!canvas.isConnected){cleanup();return;}const dt=Math.min((now-last)/1000||0,.035);last=now;if(reduced.matches||document.hidden){frame=requestAnimationFrame(draw);return;}t+=dt;ctx.clearRect(0,0,w,h);
    for(const p of particles){let dx=p.x-mouse.x,dy=p.y-mouse.y,d=Math.hypot(dx,dy);if(d<125&&d>1){p.x+=dx/d*(125-d)*dt*3;p.y+=dy/d*(125-d)*dt*3;}p.x+=p.vx*dt;p.y+=p.vy*dt;if(p.y<-50)p.y=h+40;if(p.x<-50)p.x=w+40;if(p.x>w+50)p.x=-40;if(p.y>h+60)p.y=-40;}
    for(let i=0;i<particles.length;i++){let a=particles[i];for(let j=i+1;j<particles.length;j++){let b=particles[j],d=Math.hypot(a.x-b.x,a.y-b.y);if(d<100){ctx.globalAlpha=.19*(1-d/100);ctx.strokeStyle=a.c;ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y);ctx.stroke();}}ctx.globalAlpha=.78;ctx.fillStyle=a.c;if(a.n){ctx.save();ctx.translate(a.x,a.y);ctx.rotate(Math.sin(t+a.x)*.25);ctx.font=a.s+'px sans-serif';ctx.fillText(a.n,0,0);ctx.restore();}else{ctx.beginPath();ctx.arc(a.x,a.y,a.r,0,7);ctx.fill();}}
    ctx.globalAlpha=.38;const bars=w<700?35:75;for(let i=0;i<bars;i++){let b=10+Math.abs(Math.sin(i*.36+t*3)*Math.cos(i*.13-t*2))*85;ctx.fillStyle=colors[i%5];ctx.fillRect(i*w/bars,h-b,Math.max(1,w/bars-4),b);}ctx.globalAlpha=1;
    const r=Math.min(65,w*.085);record(w*.09,h*.72+Math.sin(t)*16,r,t*.7,'#f9a8d4');record(w*.91,h*.22+Math.cos(t)*14,r,-t*.8,'#c4b5fd');
    if(mouse.x>=0){let g=ctx.createRadialGradient(mouse.x,mouse.y,0,mouse.x,mouse.y,105);g.addColorStop(0,'#c4b5fd55');g.addColorStop(1,'#c4b5fd00');ctx.fillStyle=g;ctx.fillRect(0,0,w,h);}
    for(const p of ripples){p.age+=dt;for(let i=0;i<3;i++){ctx.globalAlpha=Math.max(0,.6-p.age*.65);ctx.strokeStyle=colors[i];ctx.lineWidth=2;ctx.beginPath();ctx.arc(p.x,p.y,Math.max(0,p.age*190-i*15),0,7);ctx.stroke();}}ripples=ripples.filter(p=>p.age<1);ctx.globalAlpha=1;frame=requestAnimationFrame(draw);}
    function cleanup(){cancelAnimationFrame(frame);window.removeEventListener('resize',resize);window.removeEventListener('pointermove',move);window.removeEventListener('blur',leave);document.removeEventListener('pointerleave',leave);window.removeEventListener('pointerdown',click);canvas.remove();if(window.__musicSceneCleanup===cleanup)delete window.__musicSceneCleanup;}
    window.__musicSceneCleanup=cleanup;resize(); const fallback=document.getElementById("music-css-fallback"); if(fallback)fallback.style.display="none";window.addEventListener('resize',resize);window.addEventListener('pointermove',move,{passive:true});window.addEventListener('blur',leave);document.addEventListener('pointerleave',leave);window.addEventListener('pointerdown',click,{passive:true});frame=requestAnimationFrame(draw);
    })();
    </script>''', unsafe_allow_javascript=True)
