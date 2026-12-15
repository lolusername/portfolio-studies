const byId = id => document.getElementById(id);
const gallery = byId('gallery');
const dialog = document.querySelector('dialog');
const generate = byId('generate');
const notice = byId('notice');
const tabs = ['studies', 'originals'];
const compact = window.matchMedia('(max-width: 800px)');
compact.addEventListener('change', render);
let collections = {studies: [], originals: []};
let section = 'studies';
let selected = 0;
let timer;
let lastGallery = '';

function label(item) {
  return item.title || String(item.seed).padStart(2, '0');
}

function showImage(i) {
  const items = collections[section];
  selected = (i + items.length) % items.length;
  const item = items[selected];
  byId('detail').src = item.url;
  byId('detail').alt = item.alt;
  byId('label').textContent = item.title || 'Study ' + label(item);
  byId('download').href = item.url;
  byId('download').download = item.title
    ? item.title + '-' + (selected + 1) + '.webp' : 'Portfolio-Studies-' + label(item) + '.png';
  if (!dialog.open) dialog.showModal();
}

function render() {
  for (const tab of tabs) {
    byId(tab).setAttribute('aria-pressed', String(tab === section));
    byId(tab).querySelector('sup').textContent = collections[tab].length;
  }
  const items = collections[section];
  const perRow = compact.matches ? 2 : 3;
  const signature = section + perRow + items.map(i => i.url).join('|');
  if (signature === lastGallery) return;
  lastGallery = signature;
  gallery.classList.toggle('sources', section === 'originals');
  gallery.setAttribute('aria-label', section === 'originals' ? 'Source images' : 'Studies');
  const tiles = items.map((item, index) => {
    const tile = document.createElement('button');
    const img = document.createElement('img');
    const text = document.createElement('span');
    img.src = item.url;
    img.alt = item.alt;
    text.textContent = label(item);
    tile.className = 'tile';
    if (item.size) tile.style.setProperty('--ratio', item.size[0] / item.size[1]);
    tile.append(img, text);
    tile.onclick = () => showImage(index);
    return tile;
  });
  if (section === 'studies') {
    gallery.replaceChildren(...tiles);
    return;
  }
  // Proportional widths give the originals a common height without cropping.
  const rows = [];
  for (let i = 0; i < tiles.length; i += perRow) {
    const row = document.createElement('div');
    row.className = 'source-row';
    row.append(...tiles.slice(i, i + perRow));
    rows.push(row);
  }
  gallery.replaceChildren(...rows);
}

for (const tab of tabs) byId(tab).onclick = () => { section = tab; render(); };
byId('close').onclick = () => dialog.close();
byId('previous').onclick = () => showImage(selected - 1);
byId('next').onclick = () => showImage(selected + 1);
dialog.addEventListener('keydown', event => {
  if (event.key === 'ArrowRight') showImage(selected + 1);
  if (event.key === 'ArrowLeft') showImage(selected - 1);
});
let startTouch;
dialog.addEventListener('touchstart', e => {
  startTouch = e.touches.length === 1 ? e.touches[0] : null;
}, {passive: true});
dialog.addEventListener('touchend', e => {
  if (!startTouch) return;
  const dx = e.changedTouches[0].clientX - startTouch.clientX;
  const dy = e.changedTouches[0].clientY - startTouch.clientY;
  if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5)
    showImage(selected + (dx > 0 ? -1 : 1));
  startTouch = null;
}, {passive: true});

function message(text) {
  notice.textContent = text;
  notice.hidden = !text;
}

function displayJob(job) {
  const busy = job.state === 'running';
  generate.disabled = busy || !job.available;
  generate.querySelector('span').textContent = busy ? job.message : 'Generate four';
  message(busy ? '' : job.message);
  if (!job.available) {
    const link = document.querySelector('footer a:last-child').cloneNode(true);
    notice.append(' ', link);
  }
}

async function refresh() {
  clearTimeout(timer);
  try {
    const response = await fetch('/api/gallery', {cache: 'no-store'});
    if (!response.ok) throw Error();
    const {studies, originals, job} = await response.json();
    collections = {studies, originals};
    render();
    displayJob(job);
    if (job.state === 'running') timer = setTimeout(refresh, 1800);
  } catch {
    generate.disabled = true;
    message('Reconnecting to the local gallery…');
    timer = setTimeout(refresh, 4000);
  }
}

generate.onclick = async () => {
  generate.disabled = true;
  message('');
  try {
    const response = await fetch('/api/generate', {
      method: 'POST', headers: {'X-Portfolio-Action': 'generate'}
    });
    const job = await response.json();
    if (!response.ok) {
      await refresh();
      message(job.detail || 'Could not start rendering.');
      return;
    }
    section = 'studies';
    render();
    displayJob(job);
    timer = setTimeout(refresh, 1500);
  } catch {
    message('Reconnecting to the local gallery…');
    timer = setTimeout(refresh, 4000);
  }
};
refresh();
