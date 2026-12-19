const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1496,height:900},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/preview.html');await p.waitForTimeout(300);
await p.screenshot({path:'/mnt/project-files/notion-widgets/preview-calendar/MAILBOX-envelope-gallery.jpg',fullPage:true,type:'jpeg',quality:85});await b.close();})();
