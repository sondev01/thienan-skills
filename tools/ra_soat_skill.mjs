import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const read = p => fs.readFileSync(path.join(root, p), 'utf8').replace(/^\uFEFF/, '');
const exists = p => fs.existsSync(path.join(root, p));
const json = p => JSON.parse(read(p));
const rows = text => text.split(/\r?\n/).filter(l => l.trim().startsWith('|'))
  .map(l => l.trim().split('|').slice(1, -1).map(c => c.trim()));
const clean = s => s.replaceAll('|', '\\|').replace(/[\r\n]+/g, ' ');
const aliases = json('ra-soat/biet-danh-kiem-thu.json');
const config = json('phong-ban.json').phong_ban;
const errors = [];
const usedAliases = new Set();
const report = [
  '# Ma trận rà soát skill theo vị trí',
  '',
  'Tạo bằng `node tools/ra_soat_skill.mjs --ghi`. Nguồn là bản phát hành trong `phong-ban/`. Chức danh và nghiệp vụ lấy từ README của từng gói, chưa được xác nhận bằng danh sách nhân sự chính thức.',
  '',
  'Cột tình huống là số dòng có tên skill chính xác hoặc biệt danh đã ánh xạ. Đây là số tình huống được viết, chưa phải kết quả chạy thử. Quy định chờ duyệt lấy từ các mục còn (chưa có) trong bản phát hành.',
  ''
];
let total = 0, scenarios = 0, withoutTests = 0, pending = 0;
for (const dept of config) {
  const dir = `phong-ban/${dept.repo}`;
  const skillsDir = `${dir}/skills`;
  const skills = fs.readdirSync(path.join(root, skillsDir), { withFileTypes: true })
    .filter(e => e.isDirectory()).map(e => e.name).sort();
  const readme = rows(read(`${dir}/README.md`));
  const tests = rows(read(`${dir}/kiem-thu/tinh-huong.md`))
    .filter(r => /^\d+$/.test(r[0]));
  const mapped = new Map();
  const testIds = new Set();
  for (const r of readme) {
    const skill = r[1]?.match(/`(thienan-[^`]+)`/)?.[1];
    if (skill) {
      if (!mapped.has(skill)) mapped.set(skill, []);
      mapped.get(skill).push(r[0]);
    }
  }
  const counts = new Map(skills.map(s => [s, 0]));
  for (const r of tests) {
    const key = `${dept.repo}/${r[0]}`;
    if (testIds.has(r[0])) errors.push(`Trùng số tình huống: ${key}`);
    testIds.add(r[0]);
    if (Object.hasOwn(aliases, key)) {
      usedAliases.add(key);
      if (aliases[key].label !== r[1]) errors.push(`Nhãn biệt danh đã đổi: ${key}`);
    }
    const name = aliases[key]?.skill ?? r[1]?.replaceAll('`', '');
    if (!counts.has(name)) errors.push(`Tình huống không ánh xạ: ${key} (${r[1]})`);
    else counts.set(name, counts.get(name) + 1);
  }
  const fields = new Set();
  for (const s of skills) {
    total++;
    if (!mapped.has(s)) errors.push(`Thiếu vị trí trong README: ${s}`);
    const file = `${skillsDir}/${s}/SKILL.md`;
    if (!exists(file)) { errors.push(`Thiếu ${file}`); continue; }
    const body = read(file);
    if (!body.startsWith(`---\nname: ${s}\n`)) {
      if (!body.replaceAll('\r\n', '\n').startsWith(`---\nname: ${s}\n`)) errors.push(`Sai tên đầu tệp: ${s}`);
    }
    for (const m of body.matchAll(/(?:references|scripts)\/[\w.-]+\.\w+/g)) {
      if (!exists(`${skillsDir}/${s}/${m[0]}`)) errors.push(`Thiếu ${s}/${m[0]}`);
    }
    const ref = `${skillsDir}/${s}/references/quy-dinh-phong.md`;
    if (exists(ref)) {
      for (const r of rows(read(ref))) {
        if (r.some(c => c.includes('(chưa có)'))) fields.add(r[0]);
      }
    }
  }
  for (const s of mapped.keys()) if (!counts.has(s)) errors.push(`README trỏ skill không tồn tại: ${s}`);
  const uncovered = skills.filter(s => counts.get(s) === 0);
  if (process.argv.includes('--kiem')) {
    for (const s of uncovered) errors.push(`Chưa có tình huống ánh xạ: ${s}`);
  }
  withoutTests += uncovered.length;
  scenarios += tests.length;
  pending += fields.size;
  report.push(`## ${dept.ten}`, '',
    `${skills.length} skill · ${tests.length} tình huống · ${uncovered.length} skill chưa có tình huống ánh xạ.`, '',
    '| Vị trí theo README | Skill | Số tình huống |',
    '|---|---|---:|');
  for (const s of skills) report.push(`| ${clean((mapped.get(s) ?? ['Chưa ánh xạ']).join('; '))} | [${s}](../${skillsDir}/${s}/SKILL.md) | ${counts.get(s)} |`);
  report.push('', '**Quy định cần điền và duyệt**', '');
  if (fields.size) for (const f of fields) report.push(`- ${clean(f)}`);
  else report.push('Không thấy dòng đánh dấu (chưa có) trong tệp quy định.');
  report.push('');
}
report.splice(2, 0, `Tổng hợp **${config.length} phòng, ${total} skill, ${scenarios} tình huống, ${withoutTests} skill chưa có tình huống ánh xạ**. Có ${pending} mục quy định cần rà soát tính theo phòng.\n`);
for (const key of Object.keys(aliases)) {
  if (!usedAliases.has(key)) errors.push(`Biệt danh không còn tình huống tương ứng: ${key}`);
}
const output = report.join('\n') + '\n';
const reportPath = 'ra-soat/MA-TRAN-VI-TRI.md';
if (process.argv.includes('--kiem') && (!exists(reportPath) || read(reportPath).replaceAll('\r\n', '\n') !== output)) {
  errors.push('Ma trận đã cũ. Chạy node tools/ra_soat_skill.mjs --ghi');
}
if (errors.length) {
  console.error(errors.join('\n'));
  process.exitCode = 1;
}
if (process.argv.includes('--ghi') && !errors.length) {
  fs.writeFileSync(path.join(root, reportPath), output);
} else if (!process.argv.includes('--kiem')) {
  console.log(`${config.length} phòng, ${total} skill, ${scenarios} tình huống, ${withoutTests} skill chưa có tình huống, ${pending} mục quy định chờ rà soát.`);
}
