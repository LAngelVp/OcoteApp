const fs = require("node:fs");
const path = require("node:path");
const ts = require("typescript");

delete process.env.PGPASSWORD;
process.env.OCOTE_RUN_PG_TESTS = "0";
const original = path.resolve("backend/tools/f12_visual.cjs");
let source = fs.readFileSync(original, "utf8");
const tree = ts.createSourceFile(
  original,
  source,
  ts.ScriptTarget.Latest,
  true,
  ts.ScriptKind.JS,
);
const replacements = [];
function visit(node) {
  if (ts.isFunctionDeclaration(node) && node.name?.text === "synthetic") {
    replacements.push({
      start: node.getStart(tree),
      end: node.end,
      text: `function synthetic(route) {
      let data={items:[],next_cursor:null};
      const tasks=Array.from({length:200},(_,index)=>({id:'task-'+index,title:'Tarea sintetica '+index,
        assignee_id:actor,stage_id:'open',start_date:'2026-12-01',original_due_date:'2026-12-10',
        due_date:'2026-12-15',progress_percent:50,punctuality_status:'pending',collaboration:{}}));
      if(route==='/auth/csrf') data={csrf_token:'synthetic'};
      else if(route==='/setup-mode') data={mode:'runtime'};
      else if(route==='/setup/status') data={state:'sealed'};
      else if(route==='/auth/refresh') data={access_token:'synthetic',csrf_token:'synthetic',expires_in:900};
      else if(route==='/auth/me') data={id:actor,role:'admin',display_name:'Revision sintetica rc27',
        permissions:['administration:manage','tasks:manage','tasks:transition','analytics:read','planning:manage']};
      else if(route==='/configuration') data={revision:1,branding:{token_overrides:{}},
        flags:{kanban:true,timeline:true,analytics:true},page_sizes:[5,10,20,50]};
      else if(route==='/catalogs/workflow') data={stages:[{id:'open',name:'Abierta',kind:'open'}],transitions:[]};
      else if(route==='/catalogs/assignees') data={items:[{id:actor,display_name:'Persona sintetica'}],next_cursor:null};
      else if(route==='/kanban') data={columns:[{stage:{id:'open',name:'Abierta'},count:200,items:tasks,next_cursor:null}]};
      else if(route==='/timeline') data={items:tasks.slice(0,5),next_cursor:null,organization_timezone:'America/Mexico_City'};
      return {status:200,data};
    }`,
    });
  }
  if (
    ts.isForOfStatement(node) &&
    node.expression.getText(tree) === "[1280, 360]"
  ) {
    replacements.push({
      start: node.getStart(tree),
      end: node.end,
      text: `
      for(const width of [1280,360]) {
        await page('Emulation.setDeviceMetricsOverride',{width,height:1000,deviceScaleFactor:1,mobile:false});
        await navigate('/kanban','document.querySelectorAll(".task-card").length>0');
        const cards=await evaluate('document.querySelectorAll(".task-card").length');
        if(cards>=200) throw Error('Kanban did not virtualize: '+cards);
        await inspect('kanban-virtual-'+width);
        await evaluate('(()=>{const viewport=document.querySelector("cdk-virtual-scroll-viewport");viewport.scrollTop=49500;viewport.dispatchEvent(new Event("scroll"));})()');
        await wait('document.querySelector(".task-card")?.textContent.includes("Tarea sintetica 19")');
        await inspect('kanban-scrolled-'+width);
        await navigate('/timeline','document.querySelector(".vis-timeline") && document.querySelectorAll("tbody tr").length===5');
        await inspect('timeline-lazy-'+width);
      }`,
    });
  }
  ts.forEachChild(node, visit);
}
visit(tree);
if (replacements.length !== 2)
  throw Error("Unexpected base visual driver structure");
for (const replacement of replacements.sort(
  (first, second) => second.start - first.start,
)) {
  source =
    source.slice(0, replacement.start) +
    replacement.text +
    source.slice(replacement.end);
}
source = source
  .replaceAll("ocote-f12-", "ocote-rc27-")
  .replaceAll("nav.main-nav", ".kanban,nav.main-nav");
source = source.replace(
  "bodyLength:document.body.innerText.trim().length",
  'renderedCards:document.querySelectorAll(".task-card").length,bodyLength:document.body.innerText.trim().length',
);
source = source.replace(
  "'--disable-gpu', '--no-first-run'",
  "'--disable-gpu', '--disable-extensions', '--no-first-run'",
);
source = source.replace(
  "awaitPromise: true",
  "awaitPromise: true, timeout: 30000",
);
source = source.replace(
  "Promise.all([...document.images].map(image=>image.decode()))",
  'Promise.all([...document.images].map(async image=>{for(let attempt=0;attempt<3;attempt++){const source=image.src;try{await image.decode();if(image.src===source)return;}catch(error){if(image.src===source)throw error;}}throw Error("Image source unstable");}))',
);
source = source.replace(
  "if (socket) socket.close();",
  "if (socket && socket.readyState === WebSocket.OPEN) socket.send(JSON.stringify({id:++sequence,method:'Browser.close'})); if (socket) socket.close();",
);
source = source.replace(
  "const server = await preview();",
  "console.log('RC27_VISUAL_PREVIEW'); const server = await preview(); console.log('RC27_VISUAL_SERVER_READY');",
);
source = source.replace(
  "socket = new WebSocket(address);",
  "console.log('RC27_VISUAL_CHROME_READY'); socket = new WebSocket(address);",
);
source = source.replace(
  "const inspect = async name => {",
  "const inspect = async name => { console.log('RC27_VISUAL_INSPECT',name);",
);
new Function("require", "__dirname", "__filename", source)(
  require,
  path.dirname(original),
  original,
);
