/* Official MCA Company Master Data search via India's OGD API.
 * Caller supplies a data.gov.in key for this browser session only.
 * Name discovery checks conservative exact legal-name spelling variants.
 * OGD filters are exact-match filters; this is not fuzzy search.
 * No key or company query is persisted or sent to VARTA.
 */
(function(){
  'use strict';
  const RESOURCE_ID='4dbe5667-7b6b-41d7-82af-211562424d9a';
  const SOURCE_URL='https://www.data.gov.in/resource/registrars-companies-roc-wise-company-master-data';
  const CATALOG_URL='https://www.data.gov.in/catalog/company-master-data';
  function nameVariants(input){
    const original=String(input||'').trim().toUpperCase().replace(/\s+/g,' ');
    if(!original)return [];
    const variants=new Set();
    const add=v=>{v=String(v||'').replace(/[.,]/g,' ').replace(/\s+/g,' ').trim();if(v.length>=3&&v.length<=180)variants.add(v);};
    add(original);
    add(original.replace(/&/g,' AND '));
    add(original.replace(/\bAND\b/g,'&'));
    add(original.replace(/\bLTD\.?/g,'LIMITED'));
    add(original.replace(/\bLIMITED\b/g,'LTD'));
    add(original.replace(/\bPVT\.?/g,'PRIVATE'));
    add(original.replace(/\bPRIVATE\b/g,'PVT'));
    if(!/\b(LTD\.?|LIMITED|PVT\.?|PRIVATE)\s*$/.test(original)){add(original+' LIMITED');add(original+' LTD');}
    const expanded=original.replace(/&/g,' AND ').replace(/\bLTD\.?/g,'LIMITED').replace(/[.,]/g,' ').replace(/\s+/g,' ').trim();
    add(expanded);
    add(expanded.replace(/\bAND\b/g,'&'));
    add(expanded.replace(/\bLIMITED\b/g,'LTD'));
    return Array.from(variants).slice(0,8);
  }
  async function request(params,apiKey){
    const url=new URL('https://api.data.gov.in/resource/'+RESOURCE_ID);
    url.searchParams.set('api-key',apiKey);url.searchParams.set('format','json');url.searchParams.set('limit','100');
    Object.entries(params).forEach(([k,v])=>url.searchParams.set(k,v));
    const response=await fetch(url.toString(),{method:'GET',headers:{Accept:'application/json'}});
    if(!response.ok)throw new Error('The official OGD API returned HTTP '+response.status+'. Check the key, quota and connection.');
    const payload=await response.json();
    if(payload.status&&String(payload.status).toLowerCase()!=='ok')throw new Error('The official OGD API did not return an OK status. Check the key and request.');
    return payload;
  }
  async function search(options){
    const o=options||{},apiKey=String(o.apiKey||'').trim(),cin=String(o.cin||'').trim().toUpperCase(),companyName=String(o.companyName||'').trim();
    if(!apiKey)throw new Error('Enter your data.gov.in API key. It is used only for this request and is not saved.');
    if(Boolean(cin)===Boolean(companyName))throw new Error('Enter either a CIN/LLPIN or a company name, not both.');
    if(cin&&!/^[A-Z0-9-]{6,25}$/.test(cin))throw new Error('Check the CIN/LLPIN format and try again.');
    if(companyName.length<3||companyName.length>180)if(!cin)throw new Error('Enter a company name (3–180 characters).');
    const queries=cin?[{label:cin,params:{'filters[CIN]':cin},exact:true}]:nameVariants(companyName).map(v=>({label:v,params:{'filters[CompanyName]':v},exact:v===companyName.trim().toUpperCase()}));
    const found=new Map();let total=0,updated='';
    for(const query of queries){
      const payload=await request(query.params,apiKey);
      total+=Number(payload.total||0);updated=payload.updated_date||payload.updated||updated;
      (Array.isArray(payload.records)?payload.records:[]).forEach(record=>{
        const key=String(record.CIN||record.CompanyName||JSON.stringify(record)).toUpperCase();
        if(!found.has(key))found.set(key,{...record,_matched_query:query.label,_exact_query:query.exact});
      });
    }
    return {records:Array.from(found.values()),total,count:found.size,updated,queries:queries.map(q=>q.label),sourceUrl:SOURCE_URL,catalogUrl:CATALOG_URL,resourceId:RESOURCE_ID};
  }
  window.VartaMcaMaster=Object.freeze({search,nameVariants,sourceUrl:SOURCE_URL,catalogUrl:CATALOG_URL,resourceId:RESOURCE_ID});
})();