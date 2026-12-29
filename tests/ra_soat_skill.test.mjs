import test from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');

test('Ma trận hiện tại khớp bản phát hành và mọi skill có tình huống', () => {
  const result = spawnSync(process.execPath, ['tools/ra_soat_skill.mjs', '--kiem'], {
    cwd: root, encoding: 'utf8'
  });
  assert.equal(result.status, 0, result.stderr || result.error?.message);
});

test('Ma trận có mục cho mọi phòng trong cấu hình', () => {
  const config = JSON.parse(fs.readFileSync(path.join(root, 'phong-ban.json'), 'utf8'));
  const report = fs.readFileSync(path.join(root, 'ra-soat/MA-TRAN-VI-TRI.md'), 'utf8');
  for (const dept of config.phong_ban) {
    assert.ok(report.includes(`## ${dept.ten}`), dept.ten);
  }
});
