// Generated as sw.js beside index.html. All pictures and voices are inside the HTML.
const version='95367089367a3d';
const scope=new URL(self.registration.scope);
const prefix='chuchi-y-pipa:'+scope.pathname+':';
const cacheName=prefix+version;
const files=['index.html','manifest.webmanifest','icons/apple-touch-icon.png',
             'icons/icon-192.png','icons/icon-512.png'];
const resources=new Map(files.map(file=>{
 const url=new URL(file,scope);
 url.searchParams.set('v',version);
 return [url.pathname,url.href]
}));
const indexPath=new URL('index.html',scope).pathname;

self.addEventListener('install',event=>event.waitUntil((async()=>{
 // GitHub Pages can still serve an old directory URL after a release.
 // Precache the versioned file itself and only switch once the whole set is ready.
 const cache=await caches.open(cacheName);
 await cache.addAll([...resources.values()].map(url=>
   new Request(url,{cache:'reload',mode:'same-origin',redirect:'error'})));
 await self.skipWaiting()
})()));

self.addEventListener('activate',event=>event.waitUntil((async()=>{
 const names=await caches.keys();
 await Promise.all(names.filter(name=>name.startsWith(prefix)&&name!==cacheName)
   .map(name=>caches.delete(name)));
 await self.clients.claim()
})()));

async function openPage(url){
 const key=resources.get(indexPath);
 const target=new URL(key);
 // A newly shared link may already point to a later release than the active worker.
 if(url.searchParams.has('v'))target.searchParams.set('link',url.searchParams.get('v'));
 const controller=new AbortController();
 const timer=setTimeout(()=>controller.abort(),4500);
 try{
  const page=await fetch(target,{cache:'no-cache',mode:'same-origin',signal:controller.signal});
  if(page.ok&&page.headers.get('Content-Type')?.includes('text/html'))return page
 }catch{
  // The phone may be offline or connected to a network without Internet.
 }finally{clearTimeout(timer)}
 // Never let a transient error or stale network response overwrite the installed copy.
 return await caches.match(key,{cacheName})||Response.error()
}

self.addEventListener('fetch',event=>{
 const req=event.request;
 if(req.method!=='GET')return;
 const url=new URL(req.url);
 if(url.origin!==scope.origin)return;
 if(req.mode==='navigate'&&(url.pathname===scope.pathname||url.pathname===indexPath)){
  event.respondWith(openPage(url));return
 }
 const key=resources.get(url.pathname);
 if(key&&url.pathname!==indexPath){
  event.respondWith(caches.match(key,{cacheName}).then(hit=>hit||fetch(req)))
 }
});
