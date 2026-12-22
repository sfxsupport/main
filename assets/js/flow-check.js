(() => {
  'use strict';
  const byId = id => document.getElementById(id);
  const kinds = new Map([
    ['recordLookups', 'Get Records'], ['recordCreates', 'Create Records'],
    ['recordUpdates', 'Update Records'], ['recordDeletes', 'Delete Records']
  ]);
  const example = `<Flow xmlns="http://soap.sforce.com/2006/04/metadata">
    <loops><name>Each_Case</name><nextValueConnector><targetReference>Find_Owner</targetReference></nextValueConnector></loops>
    <recordLookups><name>Find_Owner</name><connector><targetReference>Save_Case</targetReference></connector></recordLookups>
    <recordUpdates><name>Save_Case</name><connector><targetReference>Each_Case</targetReference></connector></recordUpdates>
  </Flow>`;
  const children = el => Array.from(el.children);
  const child = (el, tag) => children(el).find(c => c.localName === tag);
  const targets = el => Array.from(el.getElementsByTagNameNS('*','targetReference'), t => t.textContent.trim());

  function check(xml) {
    const invalid = 'Choose one valid Salesforce Flow metadata XML file.';
    if (/<!DOCTYPE|<!ENTITY/i.test(xml)) throw Error(invalid);
    const root = new DOMParser().parseFromString(xml, 'application/xml').documentElement;
    if (root.localName !== 'Flow' || root.namespaceURI !== 'http://soap.sforce.com/2006/04/metadata'
        || root.getElementsByTagNameNS('*','parsererror').length) throw Error(invalid);
    const nodes = new Map(), loops = [], back = new Map(), findings = [], skipped = [];
    // Only top-level Flow elements have outgoing connectors in this diagram.
    for (const el of children(root)) {
      const name = child(el, 'name')?.textContent.trim();
      if (!name) continue;
      const type = el.localName;
      const edges = targets(el);
      // A final subflow, screen or action does not need an outgoing edge.
      if (!edges.length && !kinds.has(type) && type !== 'loops' &&
          !child(el,'locationX') && !['subflows','screens','assignments','actionCalls','decisions',
            'customErrors','apexPluginCalls','waits','transforms','collectionProcessors'].includes(type)) continue;
      if (nodes.has(name) || name.length > 255) throw Error(invalid);
      nodes.set(name, {type, edges});
      if (type === 'loops') {
        const next = child(el,'nextValueConnector');
        const exit = child(el,'noMoreValuesConnector');
        loops.push({name, first:next && targets(next)[0], exit:exit && targets(exit)[0]});
      }
      // Reverse walks may return through an inner loop's exit, but must
      // never re-enter this loop via an enclosing loop's next iteration.
      const after = child(el,'noMoreValuesConnector');
      const reverse = type === 'loops' ? (after ? targets(after) : []) : edges;
      for (const target of reverse) {
        if (!back.has(target)) back.set(target, []);
        back.get(target).push(name);
      }
    }
    if (!nodes.size) throw Error(invalid);
    if (nodes.size > 5000 || loops.length > 150) throw Error('This diagram exceeds the checker’s size limit.');
    for (const loop of loops) {
      // Intersect elements reachable from For Each with those that can return
      // to this loop. Exclude the exit, including paths through an outer loop.
      const returns = new Set([loop.name]);
      for (const name of returns) {
        for (const previous of back.get(name) || []) {
          if (previous !== loop.exit) returns.add(previous);
        }
      }
      if (!returns.has(loop.first)) {
        skipped.push(loop.name);
        continue;
      }
      const forward = new Set([loop.first]);
      for (const name of forward) {
        if (name === loop.name || name === loop.exit || !returns.has(name)) continue;
        const node = nodes.get(name);
        if (kinds.has(node.type)) findings.push({loop:loop.name, name, kind:kinds.get(node.type)});
        if (findings.length > 2000) throw Error('Too many paths to show. Review nested loops in Flow Builder.');
        node.edges.forEach(n => forward.add(n));
      }
    }
    return {loops:loops.length, findings, skipped};
  }
  const plural = (n, one, many = one + 's') => n + ' ' + (n === 1 ? one : many);
  const track = event => {
    if (typeof window.gtag === 'function') window.gtag('event', event, {form_name:'flow_fix',page_path:location.pathname});
  };
  let counts = '', saved = '', readId = 0;
  function render(result, demo) {
    const {loops,findings,skipped} = result;
    const gets = findings.filter(f => f.kind === 'Get Records').length;
    counts = [plural(loops,'loop'), plural(gets,'query','queries'), plural(findings.length-gets,'write')].join(' · ');
    if (skipped.length) counts += ' · ' + skipped.length + ' skipped';
    byId('mode').textContent = demo ? 'Example · Case follow-up' : 'Your Flow · Local check';
    byId('counts').textContent = counts;
    byId('result-title').textContent = findings.length ? plural(findings.length,'loop finding') : skipped.length ? 'Incomplete check' : 'No matching operations found';
    const list = byId('findings');
    list.replaceChildren();
    const rows = [];
    for (const {name, loop, kind} of findings) {
      const div = document.createElement('div');
      div.className = 'finding';
      const title = document.createElement('b');
      title.textContent = kind;
      div.append(title, loop + ' → ' + name);
      list.append(div);
      rows.push(kind + ' | ' + loop + ' → ' + name);
    }
    list.scrollTop = 0;
    const notes = [];
    if (skipped.length) notes.push('No complete return path detected for ' + skipped.join(', ') + '. Inspect these loops manually.');
    if (gets) notes.push('Check if one query before the loop can supply all the records.');
    if (findings.length > gets) notes.push('Collect changes and test one collection write after the loop.');
    if (!findings.length) notes.push('Check called Apex and subflows separately. Reproduce the issue in a sandbox.');
    if (loops > 1) notes.push('An element inside nested loops can appear once per loop.');
    byId('note').textContent = notes.join(' ');
    saved = ['SFX Support | Salesforce Flow checker', byId('mode').textContent, counts, ...rows, ...notes,
      'Static check only. Test single and bulk updates and verify expected record values.',
      'https://sfxsupport.com/services/salesforce-flow-checker/'].join('\n');
    byId('save').disabled = false;
    byId('share').checked = false;
    byId('attach').hidden = demo;
    byId('summary').textContent = demo ? '' : '(' + counts + ')';
    byId('issue').textContent = '';
  }
  function show(result, demo) {
    render(result,demo);
    byId('report').focus();
    byId('report').scrollIntoView({block:'nearest'});
    track(demo ? 'flow_sample_run' : 'flow_check_complete');
  }
  async function read(file) {
    if (!file) return;
    const id = ++readId;
    byId('attach').hidden = true;
    byId('share').checked = false;
    byId('save').disabled = true;
    try {
      if (file.size > 2*1024*1024) throw Error('Choose a file of 2 MiB or less.');
      const xml = await file.text();
      if (id === readId) show(check(xml), false);
    } catch (e) {
      if (id !== readId) return;
      byId('save').disabled = false;
      byId('issue').textContent = (e.name === 'Error' ? e.message : 'Could not read this file.') + ' Previous report unchanged.';
    }
  }
  byId('choose').onclick = () => byId('flow-file').click();
  byId('flow-file').onchange = e => { read(e.target.files[0]); e.target.value = ''; };
  const drop = byId('drop');
  drop.ondragover = e => { e.preventDefault(); drop.classList.add('over'); };
  drop.ondragleave = () => drop.classList.remove('over');
  drop.ondrop = e => { e.preventDefault(); drop.classList.remove('over'); read(e.dataTransfer.files[0]); };
  byId('sample').onclick = () => { ++readId; show(check(example),true); };
  byId('save').onclick = () => {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([saved], {type:'text/plain;charset=utf-8'}));
    a.download = 'sfx-flow-review.txt';
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 30000);
    track('flow_report_saved');
  };
  const form = byId('quote'), send = byId('send'), status = byId('status');
  form.addEventListener('input', () => track('flow_quote_start'), {once:true});
  form.onsubmit = async e => {
    e.preventDefault();
    if (send.disabled) return;
    const name = byId('buyer').value.trim(), email = byId('reply').value.trim();
    if (name.length < 2 || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) {
      status.textContent = 'Add your name and a valid email address.';
      return;
    }
    const details = byId('impact').value.trim();
    const summary = byId('share').checked && !byId('attach').hidden ? counts : '';
    const params = new URLSearchParams(location.search);
    const payload = {
      product:'contact', form:'flow_fix', topic:'Salesforce Flow fix quote', name, email,
      message:['Quote requested for one Salesforce Flow.', details, summary].filter(Boolean).join('\n'),
      website:byId('website').value, pagePath:location.pathname,
      utmSource:params.get('utm_source'), utmMedium:params.get('utm_medium'), utmCampaign:params.get('utm_campaign'),
      gclid:params.get('gclid'), utmTerm:params.get('utm_term'), utmContent:params.get('utm_content'),
      referrer:document.referrer ? new URL(document.referrer).origin : ''
    };
    if (location.hostname !== 'sfxsupport.com' && location.hostname !== 'www.sfxsupport.com') {
      status.textContent = 'Local preview only. No details sent.';
      return;
    }
    send.disabled = true;
    status.textContent = 'Sending…';
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 15000);
    try {
      const res = await fetch('https://leads.sfxsupport.com/api/leads', {
        method:'POST', headers:{'Content-Type':'text/plain;charset=UTF-8'},
        body:JSON.stringify(payload),signal:controller.signal
      });
      const data = await res.json();
      if (!res.ok || data.ok !== true) {
        send.disabled = false;
        status.textContent = typeof data.error === 'string' && data.error ? data.error :
          'Could not confirm receipt. Please retry or use WhatsApp.';
        return;
      }
      if (data.duplicate) {
        status.textContent = 'We already have a recent request from this email. For extra details, use WhatsApp.';
        send.disabled = false;
        return;
      }
      form.reset();
      status.textContent = 'Request received. SFX will reply by email with questions or a written scope and quote.';
      send.textContent = 'Request received';
      track('generate_lead');
    } catch {
      status.textContent = 'Could not confirm receipt. Please retry or use WhatsApp.';
      send.disabled = false;
    } finally { clearTimeout(timer); }
  };
  render(check(example),true);
  byId('choose').disabled = byId('sample').disabled = send.disabled = false;
})();
