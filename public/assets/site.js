
document.addEventListener('click',async e=>{const b=e.target.closest('.copy');if(!b)return;const t=b.previousElementSibling.textContent;
try{await navigator.clipboard.writeText(t)}catch(_){const r=document.createRange();r.selectNodeContents(b.previousElementSibling);const s=getSelection();s.removeAllRanges();s.addRange(r);try{document.execCommand('copy')}catch(__){}}
b.textContent='Tersalin';b.classList.add('ok');setTimeout(()=>{b.textContent='Salin';b.classList.remove('ok')},1500)});
