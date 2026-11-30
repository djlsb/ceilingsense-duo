import {createProfile, modelFor} from './profile.mjs';
import {Transport,ESPLoader,flashMD5} from './esp-tools.js';
const el=id=>document.getElementById(id), qs=new URLSearchParams(location.search);
const modes = new Map([["thread","1"], ["wifi","2"], ["bluetooth","3"]]);
const linked = qs.size > 0;
function single(param) {
  const values = qs.getAll(param);
  return values.length === 1 ? values[0] : null;
}
const pir = single("pir"), still = single("still");
const validFlags = [pir, still].every(value => value === "0" || value === "1");
const linkedModel = validFlags && modelFor(single("radar"), pir === "1", still === "1");
function selectOrPrompt(select, value, prompt) {
  if (!value) {
    const option = new Option(prompt, "");
    option.disabled = true;
    select.prepend(option);
  }
  select.required = true;
  select.value = value || "";
}
selectOrPrompt(el("model"), linked ? linkedModel : "pair2450", "Choose your installed hardware");
selectOrPrompt(el("mode"), linked ? modes.get(single("mode")) : "1", "Choose your connection");
const hints=["","Requires a Thread border router and Home Assistant’s Matter integration. Pair using the companion phone app.","Requires 2.4 GHz Wi-Fi and Home Assistant’s Matter integration. The companion phone app transfers your Wi-Fi credentials during pairing.","Requires a Home Assistant Bluetooth adapter or proxy in range. Advertises unencrypted presence and climate readings. Radar maps and remote tuning require an IP connection."];
let installing = false;
const compatible = Boolean(navigator.serial);
function enableInstall() {
  el("flash").disabled = installing || !compatible || !el("model").value || !el("mode").value;
}
function updateSelection() {
  el("hint").textContent = hints[Number(el("mode").value)];
  const missing = [!el("model").value && "hardware", !el("mode").value && "connection"].filter(Boolean);
  el("status").textContent = missing.length ? "This link contains an incomplete or unsupported selection. Choose your " + missing.join(" and ") + " to continue." : "";
  if (!compatible) el("status").textContent += " Open this HTTPS page in desktop Chrome or Edge to select a USB port.";
  enableInstall();
}
updateSelection();
el("model").onchange = el("mode").onchange = updateSelection;
let device;
const getJSON=async p=>{const r=await fetch(p,{cache:"no-store"});if(!r.ok)throw Error("Release manifest unavailable.");return r.json();};
el("setup").onsubmit=async e=>{
 e.preventDefault();
 if (el("flash").disabled || !el("setup").reportValidity()) return;
 installing = true;
 enableInstall();
 let transport;
 el("finish").hidden=true;el("progress").hidden=true;
 try{
  const profile=createProfile(el("name").value,Number(el("mode").value),el("model").value);
  const port=await navigator.serial.requestPort();
  el("status").textContent="Checking release and connected chip…";
  const manifest=await getJSON("firmware.json"), part=manifest[profile.mode===3?"bluetooth":"matter"];
  const response=await fetch(part.path,{cache:"no-store"});if(!response.ok)throw Error("Firmware download failed.");
  const image=new Uint8Array(await response.arrayBuffer());
  const sha=Array.from(new Uint8Array(await crypto.subtle.digest("SHA-256",image)),b=>b.toString(16).padStart(2,"0")).join("");
  if(sha!==part.sha256||image.length!==4194304)throw Error("Firmware integrity check failed.");
  image.set(profile.bytes,0x3ff000);
  transport=new Transport(port);const loader=new ESPLoader({transport,baudrate:460800,terminal:{clean(){},write(){},writeLine(){}}});
  await loader.main();
  if(loader.chip.CHIP_NAME!=="ESP32-C6")throw Error("Select the Seeed XIAO ESP32C6. No flash was erased.");
  el("progress").hidden=false;el("progress").value=0;el("status").textContent="Installing and verifying flash…";
  await loader.writeFlash({fileArray:[{data:image,address:0}],flashSize:"keep",flashMode:"keep",flashFreq:"keep",eraseAll:true,compress:true,calculateMD5Hash:flashMD5,reportProgress:(_,n,max)=>el("progress").value=n/max*100});
  device=profile;el("finish").hidden=false;
  const ble=device.mode===3;
  el("code").textContent=ble?"":device.pairing;
  el("pairHint").textContent=ble?"Accept the discovered BTHome device in Settings → Devices & services.":"On your phone choose Add Matter device → New device → Enter setup code, then enter this code.";
  el("add").href="https://my.home-assistant.io/redirect/config_flow_start/?domain="+(ble?"bthome":"matter");
  el("status").textContent="Flash verified. Pair this device below.";
  try{await loader.after();}catch{el("status").textContent+=" Unplug and reconnect the board to boot it.";}
 }catch(err){el("status").textContent=err.name==="NotFoundError"?"No USB port chosen.":String(err.message||err);}
 finally{try{await transport?.disconnect();}catch{}installing=false;enableInstall();}
};
el("backup").onclick=()=>{if(!device)return;const {bytes,...saved}=device;const url=URL.createObjectURL(new Blob([JSON.stringify({format:"ceilingsense-1",...saved},null,2)],{type:"application/json"}));const a=document.createElement("a");a.href=url;a.download="CeilingSense-"+device.name.replace(/[^a-z0-9-]/gi,"-")+".json";a.click();setTimeout(()=>URL.revokeObjectURL(url),5000);};
