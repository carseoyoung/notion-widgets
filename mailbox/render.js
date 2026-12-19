const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630}});
for(const k of ['ad','show','car','event','collab','bill','tip','etc']){
 await p.goto('file://'+process.cwd()+'/'+k+'.svg'); await p.screenshot({path:k+'.png'});}
await b.close();})();
