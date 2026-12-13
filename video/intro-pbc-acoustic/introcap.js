const {chromium}=require('playwright');const {spawn}=require('child_process');
const [W,H,U,out]=process.argv.slice(2);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:+W,height:+H}});
await p.goto('file:///tmp/intro/intro.html?u='+U);await p.waitForTimeout(800);
await p.evaluate(async()=>{await document.fonts.ready;const as=document.getAnimations();as.forEach(a=>{a.pause();a.currentTime=4000});const t=document.querySelector('.t1').parentElement;t.style.width=t.getBoundingClientRect().width+'px';t.style.whiteSpace='nowrap';});
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-r','30',out+'.tmp.mp4']);
const N=Math.round(5.6*30);
for(let i=0;i<N;i++){const t=i*1000/30;await p.evaluate(t=>document.getAnimations().forEach(a=>{a.currentTime=t}),t);
 const buf=await p.screenshot({type:'jpeg',quality:94});ff.stdin.write(buf);}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();require('fs').renameSync(out+'.tmp.mp4',out+'.mp4');})();
