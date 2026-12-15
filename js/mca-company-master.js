/* Official MCA Company Master Data lookup via India's OGD API.
 * The caller supplies a data.gov.in key for this browser session only.
 * No key or company query is persisted or sent to VARTA.
 */
(function(){
  'use strict';
  const RESOURCE_ID='4dbe5667-7b6b-41d7-82af-211562424d9a';
  const SOURCE_URL='https://www.data.gov.in/resource/registrars-companies-roc-wise-company-master-data';
  const CATALOG_URL='https://www.data.gov.in/catalog/company-master-data';
  async function search(options){
    const o=options||{},apiKey=String(o.apiKey||'').trim(),cin=String(o.cin||'').trim().toUpperCase(),companyName=String(o.companyName||'').trim().toUpperCase();
    if(!apiKey)throw new Error('Enter your data.gov.in API key. It is used only for this request and is not saved.');
    if(Boolean(cin)===Boolean(companyName))throw new Error('Enter either a CIN/LLPIN or an exact legal company name, not both.');
    if(cin&&!/^[A-Z0-9-]{6,25}$/.test(cin))throw new Error('Check the CIN/LLPIN format and try again.');
    if(companyName.length<3||companyName.length>180)if(!cin)throw new Error('Enter the exact legal company name (3–180 characters).');
    const url=new URL('https://api.data.gov.in/resource/'+RESOURCE_ID);
    url.searchParams.set('api-key',apiKey);url.searchParams.set('format','json');url.searchParams.set('limit','20');
    url.searchParams.set(cin?'filters[CIN]':'filters[CompanyName]',cin||companyName);
    const response=await fetch(url.toString(),{method:'GET',headers:{Accept:'application/json'}});
    if(!response.ok)throw new Error('The official OGD API returned HTTP '+response.status+'. Check the key, quota and connection.');
    const payload=await response.json();
    if(payload.status&&String(payload.status).toLowerCase()!=='ok')throw new Error('The official OGD API did not return an OK status. Check the key and request.');
    return {records:Array.isArray(payload.records)?payload.records:[],total:Number(payload.total||0),count:Number(payload.count||0),updated:payload.updated_date||payload.updated||'',sourceUrl:SOURCE_URL,catalogUrl:CATALOG_URL,resourceId:RESOURCE_ID};
  }
  window.VartaMcaMaster=Object.freeze({search,sourceUrl:SOURCE_URL,catalogUrl:CATALOG_URL,resourceId:RESOURCE_ID});
})();