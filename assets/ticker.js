/* أسعار السوق اليومية — the moving price tape on every page of taaa.sa (owner, 3 Dec 2026).
   Data: GET …/bird-webhook/prices (published by procurement over WhatsApp). Red ▲ = up, green ▼ = down, against the previous price.
   Hidden when there is nothing to show or the request fails. One file for every page; tokens with fallbacks. */
(function(){
var API='https://zkbwrgulnsycqqfbwkee.supabase.co/functions/v1/bird-webhook/prices';
var css='@font-face{font-family:"SAR";src:url(data:font/woff2;base64,d09GMgABAAAAAAT0AA0AAAAAC2QAAASeAAEAAAAAAAAAAAAAAAAAAAAAAAAAAAAAP0ZGVE0cGhgGYACCZhEICocEhXcLGgABNgIkAzAEIAWHLgeBBRvVCSCOwnEvSojJ5ORhKiWep9/bPPc32mdnUaW+wXeJKlVIJCg8CIfcQWViVHSETJeZqNqErgZPp/28VaAy13pTkXvNQZv4IHCbHD9In+dyevP5Cfy7K+slmC3ybGwuLx2T18L1PKA2pnPbFCvQCdbLLSJq0N0AB31thACv29f9APD1k6ZUJ0tAD4aoQDO8bhmyFC1UI+oCuAO15AO2Q8G5MwSqDefwClCi9Be6wX9nQPsMEKAeA1AQUIMaLCGACzQCljAqQE+OwoCjcu0D6kv8/x/sl6sfkIpP/3/9/WpgdgoEQAeYoIR0QACkAlSghuJ31w3LAXyr/P+vAvSAOTCAzAK5B6CBQzRNhcGgGoYLL+dYrlnFKgu9iOcEj646uXaI2W3sJ9lTI4EetCRQAgulmH6SYMZBziQb1xBipCaQaS6l0vWRWr1q1aFDnTA52r1fr8fUTpXKWvLQ4KnSwb0+PppFHxtVC1at2uXrO9JOSIUWTzV+QWdXLT0K2uhG0jpJEiZs6WjSR9KuG9Zv1u+P2q1UujpcsT1L3dNzqhQszNevVtPHSYnHKlXoGEWtDpi6yX/duUgVJGGvzwIypcpt/Ni4Jly1atcq32n6zc+V4+ld7k6gz53h7vgOHLKN10L3KkUS7kouYUcPhGVony1zOi//ctkTdm/3kAqubk+P0MptoSFlXH1d5ZyIwuAyWX7+z+picypWzAjs1xCbVaGJLgqt5qqbqg/Y6ntEjm76aneF9Yjvano5HXrdrjSkllfHmVOk+o/IY8O89mBNc9Lbwcoe28z7DRmFzSmN4wbrT5X+B/E2SdMQn2S1PFaUu1OkJfIXKxVt+w1pFa2xjdll47yrvsvczl7/4ETotcmj56Zkzxs3b+7w0ZMNx9wX7srQ8rIsghhH+yj839cG7rwS/FVUQnWXgYUdjUP+HL5C8fybvBJ6ZQRWMKOhfsi7ZqHZEz4e3TZxMtEqXR8kGN0n/5/a9jk9IKKiFlmPtlWvYKy8rF34efCtxR9snP0uNWnu7Jj8kj9HHV1INdJDNT2jhozoFXwqYPLE+VjfWDBpsq7FUrJmU3brXPVwppI6gm8PCAjcX9RU3FdX8KtcJcczkIBc+4K9C8ZdxNPL/LtD9KcF19fLgOpBtODVPMNO+5d0/C2p2BEBPefddskgYA8Aa9mMABgKQwChUg9RkbGjprcJDW9v0SJ+QccrQRhDkk6Os7mYoEtPTCIZQk6xo9ALyCFMI3lIDtjnGFLlm9EzZJUcNNIoAAUACL10ULSMoCUYAkaUk2BRfgAnwm+QoZJMytlMKIQkH0pUBpAqdhjUMjIGGlTuklr2MTzoI92UJ23+wONVGmQ40WC8UgM5iCwsRBYopXLQcHEwXzrQIVosogW4IRrFwqmv4ZzGEQ2Em8tRFmff4c5x4kDgmpXdKAOJhsMnRWOAIg8/SVZ+YGXZ5ee18vMkZYbYopod2PHxMh22lbggxy4aiTp8UzunkRxGMUliNsQgyayTKk8k+l05RzpGmT7YjNb5FSWKKTxHRVTCPj0ISoRIUaJDEZowhCWctufXnHPwkJG/e0pZDQA=) format("woff2");font-weight:100 500;unicode-range:U+20C1}'+
'.tk{position:fixed;inset-inline:0;bottom:0;z-index:70;height:40px;display:flex;align-items:stretch;background:var(--navy,#1d2533);color:var(--on-dark,#fff);font-family:-apple-system,BlinkMacSystemFont,"IBM Plex Sans Arabic",system-ui,sans-serif;font-size:var(--fs-sm,15px);line-height:1;box-shadow:var(--sh-2,0 1px 2px rgb(29 37 51/.08),0 12px 32px rgb(29 37 51/.12));direction:rtl}'+
'.tk-l{flex:none;display:flex;align-items:center;gap:var(--s-2,8px);padding:0 var(--s-4,16px);background:var(--primary,#c62026);font-weight:600;white-space:nowrap}'+
'.tk-l small{font-weight:400;opacity:.85}'+
'.tk-v{flex:1;overflow:hidden;display:flex;align-items:center}'+
'.tk-r{display:inline-flex;flex:none;white-space:nowrap;animation:tk-run var(--tk-d,60s) linear infinite}'+
'.tk:hover .tk-r,.tk:focus-within .tk-r{animation-play-state:paused}'+
'.tk-g{display:inline-flex;gap:var(--s-8,32px);padding-inline-start:var(--s-8,32px)}'+
'.tk-i{display:inline-flex;align-items:center;gap:var(--s-2,8px)}'+
'.tk-i b{font-weight:600}.tk-i .u{opacity:.7}'+
'.tk-i .sar{font-family:"SAR"}'+
'.tk-up{color:#ff8a80}.tk-dn{color:#7ee2a8}.tk-eq{opacity:.6}'+
'@keyframes tk-run{from{transform:translateX(0)}to{transform:translateX(50%)}}'+
'@media (prefers-reduced-motion:reduce){.tk-r{animation:none}.tk-v{overflow-x:auto}.tk-g+.tk-g{display:none}}'+
'@media (max-width:600px){.tk-l small{display:none}}'+
'body.has-tk{padding-bottom:40px}';
function esc(t){return String(t).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function fmt(n){return Number(n).toLocaleString('en-US',{maximumFractionDigits:2})}
function item(x){var a=x.ch===null||x.ch===undefined?'':x.ch>0?'<span class="tk-up" title="ارتفاع">▲ '+fmt(x.ch)+'</span>':x.ch<0?'<span class="tk-dn" title="انخفاض">▼ '+fmt(-x.ch)+'</span>':'<span class="tk-eq" title="بدون تغيير">●</span>';
 return '<span class="tk-i"><b>'+esc(x.t)+'</b><span>'+fmt(x.p)+' <span class="sar">⃁</span></span><span class="u">/ '+esc(x.u)+'</span>'+a+'</span>'}
function day(iso){try{return new Date(iso).toLocaleDateString('ar-SA-u-nu-latn-ca-gregory',{day:'numeric',month:'long'})}catch(e){return ''}}
fetch(API).then(function(r){return r.ok?r.json():null}).then(function(d){if(!d||!d.items||!d.items.length)return;
 var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
 var g=d.items.map(item).join('');
 var bar=document.createElement('div');bar.className='tk';bar.setAttribute('role','region');bar.setAttribute('aria-label',d.src||'أسعار السوق اليومية');
 bar.innerHTML='<div class="tk-l">'+esc(d.src||'أسعار السوق اليومية')+(d.at?' <small>'+esc(day(d.at))+'</small>':'')+'</div><div class="tk-v" tabindex="0"><div class="tk-r"><div class="tk-g">'+g+'</div><div class="tk-g" aria-hidden="true">'+g+'</div></div></div>';
 bar.style.setProperty('--tk-d',Math.max(30,d.items.length*8)+'s');
 document.body.appendChild(bar);document.body.classList.add('has-tk')}).catch(function(){});
})();
