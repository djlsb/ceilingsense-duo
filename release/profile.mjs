export const models = {
  pair2450:[0,false], pair2460:[1,false], closetPir:[14,true],
  closetStill:[6,true], closet2450:[10,true], closet2460:[11,true],
  closetPair2450:[2,true], closetPair2460:[3,true]
};
export function modelFor(radar, pir, still) {
  return Object.keys(models).find(key => {
    const [bits, closet] = models[key];
    return closet === pir && !(bits & 8) === still &&
      ((bits & 4) ? "none" : (bits & 1) ? "ld2460" : "ld2450") === radar;
  });
}
export function createProfile(name, mode, model) {
  const raw = new TextEncoder().encode(name.trim());
  if (!raw.length || raw.length > 28 || /[\x00-\x1f\x7f]/.test(name)) throw Error("Use a sensor name of 1–28 UTF-8 bytes.");
  if (![1,2,3].includes(mode) || !Object.hasOwn(models,model)) throw Error("Select a valid build.");
  const rand = () => crypto.getRandomValues(new Uint32Array(1))[0];
  let pin;
  do { pin = 1 + rand()%99999998; } while (/^(\d)\1{7}$/.test(String(pin).padStart(8,"0")) || [12345678,87654321].includes(pin));
  const bytes = new Uint8Array(92), view = new DataView(bytes.buffer), discriminator = rand()%4096;
  bytes.set(new TextEncoder().encode("CSDUO001"));
  view.setUint32(8,mode,true); view.setUint32(12,pin,true); view.setUint32(16,discriminator,true);
  bytes.set(raw,20); crypto.getRandomValues(bytes.subarray(52,84));
  view.setUint32(84,models[model][0],true);
  let hash = 2166136261;
  for(const b of bytes.subarray(0,88)) hash = Math.imul(hash ^ b,16777619) >>> 0;
  view.setUint32(88,hash,true);
  return {bytes, name:name.trim(), model, mode, key:Array.from(bytes.subarray(52,84),b=>b.toString(16).padStart(2,"0")).join(""), pairing:manualCode(pin,discriminator)};
}
export function manualCode(pin, discriminator) {
  const short = discriminator >> 8;
  const digits = String(short >> 2) + String(((short & 3)<<14) | (pin & 16383)).padStart(5,"0") + String(pin >> 14).padStart(4,"0");
  const d=["0123456789","1234067895","2340178956","3401289567","4012395678","5987604321","6598710432","7659821043","8765932104","9876543210"];
  const p=["0123456789","1576283094","5803796142","8916043527","9453126870","4286573901","2793806415","7046913258"];
  let c=0;
  Array.from(digits).reverse().forEach((v,i)=>c=Number(d[c][p[(i+1)%8][v]]));
  return digits+"0432156789"[c];
}
