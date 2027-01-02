// Dog TV uploads in YouTube Studio. Loads after studio-upload2.js (hook for the file chooser, zlive, zsched, zdate, ztime, zread, zdone).
// Needs window.__SHA = commit of the upload branch, window.__CHAN = the channel's exact name. Never clicks Public or Schedule.
// dget(id): fetches the pieces, puts the mp4 together, compares size and SHA-256. Long: start it, then poll window.__dog.
window.dget = async (id) => { const s = window.__dog = { id, state: 'fetching', got: 0 }; try {
  const g = async p => { const r = await fetch(window.__RAW() + p); if (!r.ok) throw new Error(p + ' HTTP ' + r.status); return r; };
  const m = s.m = await (await g(id + '.json')).json(), c = {}; for (const n of new Set(m.parts)) { c[n] = await (await g(n)).blob(); s.got += c[n].size; }
  const f = s.file = new File(m.parts.map(n => c[n]), m.file, { type: 'video/mp4' }); if (f.size !== m.size) throw new Error('size ' + f.size + ' instead of ' + m.size);
  if (f.size < 1.2e9) { s.state = 'checking'; const h = new Uint8Array(await crypto.subtle.digest('SHA-256', await f.arrayBuffer())); if ([...h].map(x => x.toString(16).padStart(2, '0')).join('') !== m.sha256) throw new Error('sha differs'); s.sha = true; }
  if (m.thumb) { const t = await (await g(m.thumb)).blob(); s.thumb = new File([t], m.thumb, { type: 'image/jpeg' }); } s.state = 'ready'; } catch (e) { s.state = 'error'; s.error = String(e); } };
window.dup = async () => { const s = window.__dog, sl = ms => new Promise(r => setTimeout(r, ms)), out = {}; if (!s || s.state !== 'ready') return { error: 'not ready' };
  out.chan = (document.querySelector('#entity-name') || {}).innerText; if (out.chan !== window.__CHAN || !location.href.includes(s.m.channel_id)) return { error: 'wrong channel', out };
  const live = window.zlive(s.m.title); if (!live.rows_read && !/No content available|Upload videos/.test(document.body.innerText)) return { error: 'list not read' }; if (live.live.length) return { error: 'already there', live };
  window.__q = []; window.__q.push(s.file); (document.querySelector('ytcp-button.ytcpAppHeaderCreateIcon button') || document.querySelector('ytcp-button.ytcpAppHeaderCreateIcon')).click(); await sl(1200);
  const up = [...document.querySelectorAll('tp-yt-paper-item')].find(e => /Upload videos/.test(e.innerText)); if (!up) return { error: 'no upload item', out }; up.click(); await sl(2500);
  const sel = document.querySelector('#select-files-button'); if (!sel) return { error: 'no select', out }; sel.click(); await sl(8000);
  const d = document.querySelector('ytcp-uploads-dialog'); out.text = d.innerText.slice(0, 500); return out; };
window.dfill = async () => { const s = window.__dog, sl = ms => new Promise(r => setTimeout(r, ms)), d = document.querySelector('ytcp-uploads-dialog'), m = s.m;
  const set = (q, t) => { const el = d.querySelector(q); el.focus(); document.execCommand('selectAll'); document.execCommand('insertText', false, t); if (el.innerText.trim() !== t.trim()) { el.textContent = t; el.dispatchEvent(new InputEvent('input', { bubbles: true, inputType: 'insertText', data: t })); } return el.innerText; };
  const t = set('ytcp-video-title #textbox', m.title), e = set('ytcp-video-description #textbox', m.description);
  const k = d.querySelector('tp-yt-paper-radio-button[name="VIDEO_MADE_FOR_KIDS_NOT_MFK"]'); k.click(); await sl(900);
  const tu = d.querySelector('ytcp-thumbnail-uploader') || d; if (s.thumb) { const i = tu.querySelector('input[type=file]'); window.__q = [s.thumb]; if (i) i.click(); else { const b = [...tu.querySelectorAll('*')].find(x => x.children.length === 0 && /Upload file/.test(x.textContent)); if (b) b.click(); } await sl(4000); } else window.__q = [];
  return { title: t, desc: e.length + '/' + m.description.length, notForKids: k.getAttribute('aria-checked'), thumb: [...tu.querySelectorAll('img')].map(x => (x.src || '').slice(0, 30)), left: window.__q.length, link: (d.innerText.match(/https:\/\/youtu[^\s]+/) || [])[0], head: d.innerText.slice(0, 300) }; };
'dog ready';
