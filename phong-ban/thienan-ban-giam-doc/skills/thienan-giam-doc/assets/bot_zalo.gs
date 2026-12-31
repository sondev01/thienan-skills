/**
 * @OnlyCurrentDoc
 *
 * TRỢ LÝ GIÁM ĐỐC: nhắc việc qua Zalo mỗi sáng, đọc từ chính bảng tính này.
 * Cài: Tiện ích mở rộng > Apps Script, xóa mã có sẵn, dán toàn bộ tệp này, bấm Lưu, tải lại bảng tính.
 * Sau đó dùng menu "Trợ lý" trên bảng tính, không cần mở lại trang mã.
 *
 * Bot Token được cất trong kho riêng của người cài. Không ghi token vào ô hoặc vào mã này.
 * Quy tắc xếp việc giống công cụ ban_tin.py của skill thienan-giam-doc: sửa một bên thì sửa cả bên kia.
 */

var MUI_GIO = 'Asia/Ho_Chi_Minh';
var ZALO = 'https://bot-api.zaloplatforms.com/bot';
var TRANG = ['cong_trinh', 'thu_chi', 'viec_giao', 'han', 'quyet_dinh', 'cai_dat'];
var MAC_DINH = {muc_tien_toi_thieu: 0, cham_vang: 5, cham_do: 10, so_lieu_cu_sau_ngay: 10, nhac_truoc_ngay: 3,
  nhac_truoc_han_hop_dong_ngay: 14, so_viec_toi_da_moi_tin: 5, xem_tien_truoc_ngay: 30, gio_gui_zalo: 7};

// ---------- Menu ----------

function onOpen() {
  SpreadsheetApp.getUi().createMenu('Trợ lý')
    .addItem('Xem tin nhắc hôm nay', 'xemTin')
    .addSeparator()
    .addItem('1. Cài Zalo (nhập Bot Token)', 'caiZalo')
    .addItem('2. Kết nối người nhận', 'ketNoi')
    .addItem('3. Gửi thử', 'guiThu')
    .addItem('4. Bật nhắc mỗi sáng', 'batNhac')
    .addSeparator()
    .addItem('Tắt nhắc', 'tatNhac')
    .addItem('Xem tình trạng', 'tinhTrang')
    .addItem('Xóa các dòng MẪU', 'xoaMau')
    .addToUi();
}

function bao(chu) { SpreadsheetApp.getUi().alert('Trợ lý', chu, SpreadsheetApp.getUi().ButtonSet.OK); }
function kho() { return PropertiesService.getUserProperties(); }

function xemTin() { bao(lapTin()); }

function caiZalo() {
  var ui = SpreadsheetApp.getUi();
  var o = ui.prompt('Cài Zalo', 'Dán Bot Token mà Zalo gửi cho anh/chị khi tạo bot:', ui.ButtonSet.OK_CANCEL);
  if (o.getSelectedButton() !== ui.Button.OK) return;
  var token = o.getResponseText().trim();
  if (!/^\d+:\S+$/.test(token)) return bao('Token chưa đúng dạng. Token có dạng dãy số, dấu hai chấm, rồi một chuỗi ký tự.');
  var tl = goiZalo('getMe', {}, token);
  if (!tl.ok) return bao('Zalo không nhận token này: ' + (tl.description || 'không rõ lý do') + '. Kiểm tra lại rồi dán lần nữa.');
  kho().setProperty('ZALO_TOKEN', token);
  kho().deleteProperty('ZALO_CHAT');
  var ten = tl.result && (tl.result.account_name || tl.result.name) || '';
  bao('Đã nhận bot ' + ten + '.\n\nTiếp theo: mở Zalo, nhắn một câu bất kỳ cho bot, rồi chọn Trợ lý > 2. Kết nối người nhận.');
}

function ketNoi() {
  if (!kho().getProperty('ZALO_TOKEN')) return bao('Chưa có token. Làm bước 1 trước.');
  var ui = SpreadsheetApp.getUi();
  for (var lan = 0; lan < 3; lan++) {
    var tl = goiZalo('getUpdates', {timeout: 15});
    if (!tl.ok && tl.error_code !== 408) return bao('Zalo báo lỗi: ' + (tl.description || tl.error_code));
    var kq = [].concat(tl.ok && tl.result || []);
    for (var i = kq.length - 1; i >= 0; i--) {
      var m = kq[i].message;
      if (!m || !m.chat || m.chat.chat_type === 'GROUP') continue;
      var ten = m.from && (m.from.display_name || m.from.name) || 'không rõ tên';
      var ok = ui.alert('Kết nối người nhận', 'Nhận được tin từ: ' + ten + '\n\nGửi nhắc việc cho người này?', ui.ButtonSet.YES_NO);
      if (ok === ui.Button.YES) {
        kho().setProperty('ZALO_CHAT', String(m.chat.id));
        kho().setProperty('ZALO_TEN', ten);
        return bao('Đã kết nối với ' + ten + '. Chọn Trợ lý > 3. Gửi thử.');
      }
    }
  }
  bao('Chưa thấy tin nhắn nào. Mở Zalo, nhắn một câu cho bot, rồi chọn lại bước này.');
}

function guiThu() {
  var tl = guiZalo(lapTin());
  bao(tl.ok ? 'Đã gửi. Mở Zalo để xem.' : 'Chưa gửi được: ' + (tl.description || tl.error_code));
}

function batNhac() {
  if (!kho().getProperty('ZALO_CHAT')) return bao('Chưa kết nối người nhận. Làm bước 1 và 2 trước.');
  var gio = Math.min(23, Math.max(0, Math.floor(caiDat(docSo().cai_dat, {loi: []}).gio_gui_zalo)));
  xoaLich();
  ScriptApp.newTrigger('guiSang').timeBased().everyDays(1).atHour(gio).inTimezone(MUI_GIO).create();
  bao('Đã bật. Mỗi sáng trợ lý gửi một tin trong khoảng ' + gio + ' đến ' + (gio + 1) + ' giờ.\nSáng nào không có tin nghĩa là trợ lý đang lỗi: chọn Trợ lý > Xem tình trạng.');
}

function tatNhac() { xoaLich(); bao('Đã tắt nhắc mỗi sáng.'); }

function xoaLich() {
  ScriptApp.getProjectTriggers().forEach(function (t) { if (t.getHandlerFunction() === 'guiSang') ScriptApp.deleteTrigger(t); });
}

function tinhTrang() {
  var k = kho(), bat = ScriptApp.getProjectTriggers().some(function (t) { return t.getHandlerFunction() === 'guiSang'; });
  bao('Bot Token: ' + (k.getProperty('ZALO_TOKEN') ? 'đã có' : 'CHƯA CÓ') +
    '\nNgười nhận: ' + (k.getProperty('ZALO_CHAT') ? k.getProperty('ZALO_TEN') : 'CHƯA KẾT NỐI') +
    '\nNhắc mỗi sáng: ' + (bat ? 'đang bật' : 'ĐANG TẮT') +
    '\nLần gửi gần nhất: ' + (k.getProperty('LAN_CUOI') || 'chưa gửi'));
}

function xoaMau() {
  var ui = SpreadsheetApp.getUi();
  if (ui.alert('Xóa các dòng MẪU', 'Xóa mọi dòng có chữ MẪU ở các trang, trừ Hướng dẫn và Cài đặt?', ui.ButtonSet.YES_NO) !== ui.Button.YES) return;
  var n = 0;
  SpreadsheetApp.getActive().getSheets().forEach(function (s) {
    if (['cong_trinh', 'thu_chi', 'viec_giao', 'han', 'quyet_dinh', 'cong_no', 'phat_sinh', 'viec_sap_toi', 'nhan_su_chu_chot', 'vat_tu_mua_sam', 'chi_tieu_phong'].indexOf(slug(s.getName())) < 0) return;
    var o = s.getDataRange().getValues();
    for (var i = o.length - 1; i > 0; i--) {
      if (o[i].some(function (v) { return String(v).indexOf('MẪU') === 0; })) { s.getRange(i + 1, 1, 1, o[0].length).clearContent(); n++; }
    }
  });
  bao('Đã xóa ' + n + ' dòng mẫu.');
}

// ---------- Gửi ----------

function guiSang() {
  var tl = guiZalo(lapTin());
  if (!tl.ok) throw new Error('Không gửi được Zalo: ' + (tl.description || tl.error_code));
}

function guiZalo(chu) {
  var chat = kho().getProperty('ZALO_CHAT');
  if (!chat) return {ok: false, description: 'chưa kết nối người nhận (Trợ lý > bước 2)'};
  var tl = goiZalo('sendMessage', {chat_id: chat, text: chu});
  kho().setProperty('LAN_CUOI', Utilities.formatDate(new Date(), MUI_GIO, 'dd/MM/yyyy HH:mm') + (tl.ok ? ' thành công' : ' LỖI: ' + (tl.description || tl.error_code)));
  return tl;
}

function goiZalo(lenh, nd, token) {
  token = token || kho().getProperty('ZALO_TOKEN');
  if (!token) return {ok: false, description: 'chưa có Bot Token (Trợ lý > bước 1)'};
  try {
    var r = UrlFetchApp.fetch(ZALO + token + '/' + lenh, {method: 'post', contentType: 'application/json', payload: JSON.stringify(nd), muteHttpExceptions: true});
    return JSON.parse(r.getContentText());
  } catch (e) {
    // Lỗi mạng có thể chứa cả địa chỉ kèm token: không đưa nguyên văn ra ngoài.
    return {ok: false, description: 'không liên lạc được với Zalo hoặc trả lời không đọc được'};
  }
}

// ---------- Đọc sổ ----------

function docSo() {
  var kq = {};
  SpreadsheetApp.getActive().getSheets().forEach(function (s) {
    var k = slug(s.getName());
    if (TRANG.indexOf(k) >= 0) kq[k] = thanhDong(s.getDataRange().getValues());
  });
  var thieu = TRANG.filter(function (t) { return !kq[t]; });
  if (thieu.length) throw new Error('Thiếu trang: ' + thieu.join(', ') + '. Không đổi tên các trang của sổ.');
  return kq;
}

function lapTin() {
  var nay = Utilities.formatDate(new Date(), MUI_GIO, 'yyyy-MM-dd');
  return phanTich(docSo(), ngaySo(nay)).tin;
}

// ---------- Quy tắc (thuần tính toán, ngày là số ngày tính từ 01/01/1970) ----------

function slug(v) {
  return String(v === null || v === undefined ? '' : v).trim().toLowerCase().replace(/đ/g, 'd').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '_').replace(/^_+|_+$/g, '');
}

function trong(v) { return v === null || v === undefined || String(v).trim() === ''; }
function chu(d, cot) { return trong(d[cot]) ? '' : String(d[cot]).trim(); }

function gon(s) { return s.length <= 110 ? s : s.slice(0, 107) + '...'; }
function tenCt(d) { return gon(chu(d, 'cong_trinh')) || 'dòng ' + d._hang + ' chưa ghi tên'; }

function thanhDong(o) {
  var cot = o[0].map(slug), kq = [];
  for (var i = 1; i < o.length; i++) {
    if (o[i].every(trong)) continue;
    var d = {_hang: i + 1};
    for (var j = 0; j < cot.length; j++) if (cot[j]) d[cot[j]] = o[i][j];
    kq.push(d);
  }
  return kq;
}

/** 'yyyy-MM-dd', 'dd/MM/yyyy' hoặc Date thành số ngày; sai thì null. */
function ngaySo(v) {
  var y, m, d, k;
  if (Object.prototype.toString.call(v) === '[object Date]') v = Utilities.formatDate(v, SpreadsheetApp.getActive().getSpreadsheetTimeZone(), 'yyyy-MM-dd');
  v = String(v).trim().slice(0, 10);
  if ((k = /^(\d{4})-(\d{1,2})-(\d{1,2})$/.exec(v))) { y = +k[1]; m = +k[2]; d = +k[3]; }
  else if ((k = /^(\d{1,2})\/(\d{1,2})\/(\d{4})$/.exec(v))) { y = +k[3]; m = +k[2]; d = +k[1]; }
  else return null;
  var t = new Date(Date.UTC(y, m - 1, d));
  return t.getUTCMonth() === m - 1 && t.getUTCDate() === d ? Math.round(t.getTime() / 864e5) : null;
}

function ngayChu(n) {
  var t = new Date(n * 864e5);
  return ('0' + t.getUTCDate()).slice(-2) + '/' + ('0' + (t.getUTCMonth() + 1)).slice(-2);
}

function docSoO(r, d, cot, trang, pct) {
  var v = d[cot];
  if (trong(v)) return null;
  if (typeof v !== 'number') {
    var s = String(v).trim().replace(/%+$/, '').trim();
    if (!/^-?\d+(\.\d{1,2})?$/.test(s)) { r.loi.push(trang + ' dòng ' + d._hang + ': \'' + String(v).trim() + '\' không đọc được là số'); return null; }
    v = parseFloat(s);
  }
  if (pct && v > 0 && v < 1) { r.loi.push(trang + ' dòng ' + d._hang + ': gõ 60 cho 60%, không để dạng phần trăm'); return null; }
  if ((v < 0 && trang !== 'Cài đặt') || (pct && v > 100)) { r.loi.push(trang + ' dòng ' + d._hang + ': ' + v + ' không hợp lệ ở cột này'); return null; }
  if (pct && v === 1) r.loi.push(trang + ' dòng ' + d._hang + ': đang hiểu là 1%, nếu là 100% thì gõ 100');
  return v;
}

function docNgayO(r, d, cot, trang) {
  if (trong(d[cot])) return null;
  var n = ngaySo(d[cot]);
  if (n === null) r.loi.push(trang + ' dòng ' + d._hang + ': \'' + d[cot] + '\' không đọc được là ngày');
  return n;
}

function caiDat(ds, r) {
  var k = {};
  for (var x in MAC_DINH) k[x] = MAC_DINH[x];
  ds.forEach(function (d) {
    var m = slug(d.muc);
    if (m === 'ngay_chot_so_du') k[m] = docNgayO(r, d, 'gia_tri', 'Cài đặt');
    else if (m && m !== 'don_vi_tien') {
      var v = docSoO(r, d, 'gia_tri', 'Cài đặt');
      if (v !== null && v <= 0 && MAC_DINH.hasOwnProperty(m) && m !== 'muc_tien_toi_thieu') r.loi.push('Cài đặt dòng ' + d._hang + ': phải lớn hơn 0, đang dùng mức mặc định ' + MAC_DINH[m]);
      else if (v !== null) k[m] = v;
    }
  });
  return k;
}

function kep(x) { return Math.max(0, Math.min(1, x)); }

function danhGia(d, k, nay, r) {
  function s(cot, pct) { return docSoO(r, d, cot, 'Công trình', pct); }
  var dauTu = slug(d.loai) === 'dau_tu', at = slug(d.an_toan_chat_luong), diem = 0, thieu = false, do_ = false, vang = false;
  var hd = s('gia_hop_dong'), von = s('gia_von_ke_hoach'), kh = s('ke_hoach', true), tt = s('thuc_te', true), chi = s('chi_phi_da_chi'), uoc = s('uoc_chi_con_lai');
  var nt = s('da_nghiem_thu'), thu = s('da_thu'), truoc = s('diem_ky_truoc'), chot = docNgayO(r, d, 'ngay_chot', 'Công trình');
  var dong = 'Công trình dòng ' + d._hang + ': ', chuaLam = kh === 0 && tt === 0;
  if (chot !== null && chot > nay) { r.loi.push(dong + 'ngày chốt ở tương lai'); chot = null; }
  if (['nhan_thau', 'dau_tu'].indexOf(slug(d.loai)) < 0) r.loi.push(dong + 'chưa chọn Loại, đang coi là nhận thầu');
  if (nt !== null && thu !== null && thu > nt) r.loi.push(dong + 'đã thu lớn hơn đã nghiệm thu, kiểm có lẫn tiền tạm ứng không');
  if (!dauTu) {
    var cpi = von && tt && chi ? von * tt / 100 / chi : null;
    var cuoi = chi !== null && uoc !== null ? chi + uoc : (cpi && tt >= 10 ? von / cpi : null);
    var lai = hd !== null && cuoi !== null ? hd - cuoi : null, laiKh = hd !== null && von !== null ? hd - von : null;
    if (lai === null || laiKh === null || laiKh <= 0) thieu = true; else diem += 25 * kep(lai / laiKh);
    if (lai !== null && lai < 0) do_ = true;
    else if (lai !== null && laiKh !== null && laiKh > 0 && lai < 0.5 * laiKh) { if (lai < 0.2 * laiKh) do_ = true; else vang = true; }
    else if (uoc !== null && cpi && tt >= 10 && hd !== null && hd - von / cpi < 0) vang = true;
    var lam = hd && tt ? hd * tt / 100 : null;
    if (lam && nt !== null && thu !== null) {
      diem += 10 * Math.min(1, nt / lam) + (nt ? 10 * Math.min(1, thu / nt) : 0);
      if (nt < 0.7 * lam) vang = true;
    } else thieu = true;
  }
  if (kh === null || tt === null) thieu = true;
  else {
    var cham = kh - tt;
    diem += 20 * kep(1 - cham / (2 * k.cham_do));
    if (cham >= k.cham_do || (cham >= k.cham_vang && tt < 0.5 * kh)) do_ = true; else if (cham >= k.cham_vang) vang = true;
  }
  [[at, {tot: 15, can_xu_ly: 8, nghiem_trong: 0}, true], [slug(d.phap_ly), {du: 10, dang_cho: 5, thieu: 0}, !chuaLam], [slug(d.nguon_luc), {du: 10, cang: 5, thieu: 0}, false]].forEach(function (x) {
    if (!x[1].hasOwnProperty(x[0])) { thieu = true; return; }
    diem += x[1][x[0]];
    if (x[1][x[0]] === 0) { if (x[2]) do_ = true; else vang = true; }
  });
  var tong = !thieu && !dauTu && !chuaLam ? Math.floor(diem + 0.5) : null;
  if (tong !== null && truoc !== null && truoc - tong >= 10) vang = true;
  var cu = chot === null || nay - chot > k.so_lieu_cu_sau_ngay, mau;
  if (do_) mau = 'ĐỎ'; // số cũ không được che việc nặng
  else if (chuaLam) mau = 'CHƯA KHỞI CÔNG';
  else if (cu) mau = 'SỐ CŨ';
  else if (tong !== null && tong < 50) mau = 'ĐỎ';
  else if (vang || (tong !== null && tong < 70)) mau = 'VÀNG';
  else mau = thieu ? 'CHƯA ĐỦ SỐ' : 'XANH';
  return {ten: tenCt(d), mau: mau, diem: tong, cu: cu};
}

/** Ngày đầu tiên tiền xuống dưới mức tối thiểu, chỉ tính khoản thu chắc chắn. */
function doTien(ds, k, nay, r) {
  var cuoi = nay + Math.floor(k.xem_tien_truoc_ngay), viec = {}, coDu = k.so_du_tien !== undefined, moc = k.ngay_chot_so_du;
  ds.forEach(function (d) {
    if (slug(d.da_xong) === 'co') return;
    var n = docNgayO(r, d, 'ngay', 'Thu chi'), t = docSoO(r, d, 'so_tien', 'Thu chi'), loai = slug(d.thu_chi);
    if (n === null || t === null || (loai !== 'thu' && loai !== 'chi')) { r.loi.push('Thu chi dòng ' + d._hang + ': thiếu ngày, số tiền hoặc chưa ghi Thu/Chi'); return; }
    if (loai === 'thu' && n < nay) return;
    n = Math.max(n, nay);
    if (n > cuoi) return;
    var o = viec[n] || (viec[n] = [0, 0]);
    if (loai === 'chi') o[0] += t; else if (slug(d.chac_chan) === 'co') o[1] += t;
  });
  var kq = {co: coDu, cu: moc === undefined || moc === null || nay - moc > 3, thieu: null};
  if (!coDu) return kq;
  var du = k.so_du_tien;
  if (du < k.muc_tien_toi_thieu) kq.thieu = nay;
  Object.keys(viec).map(Number).sort(function (a, b) { return a - b; }).forEach(function (n) {
    du -= viec[n][0];
    if (kq.thieu === null && du < k.muc_tien_toi_thieu) kq.thieu = n;
    du += viec[n][1];
  });
  return kq;
}

function con(n) { return n < 0 ? 'QUÁ HẠN ' + (-n) + ' ngày' : n === 0 ? 'hôm nay' : 'còn ' + n + ' ngày'; }

function lapNhac(so, k, nay, r) {
  var ds = [];
  function them(loai, thuTu, n, nd) { ds.push([loai === 'NGUY HIỂM' ? 0 : n <= 0 ? 1 : 2, n > 0 ? n : 0, thuTu, n, ds.length, loai + ': ' + nd]); }
  so.cong_trinh.forEach(function (d) {
    if (slug(d.an_toan_chat_luong) === 'nghiem_trong') them('NGUY HIỂM', 0, 0, tenCt(d) + (chu(d, 'mo_ta_an_toan') ? ': ' + gon(chu(d, 'mo_ta_an_toan')) : ' có vấn đề an toàn, chất lượng nghiêm trọng, sổ chưa ghi lỗi gì, ở đâu'));
  });
  so.quyet_dinh.forEach(function (d) {
    var tt = slug(d.trang_thai), h;
    if (tt === 'cho_quyet') {
      h = docNgayO(r, d, 'han_quyet', 'Quyết định');
      if (h === null) r.loi.push('Quyết định dòng ' + d._hang + ': chưa có hạn quyết');
      else if (h - nay <= k.nhac_truoc_ngay) them('QUYẾT', 1, h - nay, gon(chu(d, 'can_quyet')) + ' (' + con(h - nay) + ')');
    } else if (tt === 'da_quyet' && slug(d.da_xem_lai) !== 'co') {
      h = docNgayO(r, d, 'ngay_xem_lai', 'Quyết định');
      if (h !== null && h <= nay) them('XEM LẠI', 4, h - nay, gon(chu(d, 'can_quyet')) + ' (đã quyết, đến ngày so với thực tế)');
    }
  });
  so.han.forEach(function (d) {
    if (slug(d.trang_thai) === 'xong') return;
    var h = docNgayO(r, d, 'ngay_het_han', 'Hạn');
    if (h === null) { r.loi.push('Hạn dòng ' + d._hang + ': chưa có ngày hết hạn'); return; }
    var truoc = docSoO(r, d, 'phai_lam_truoc_ngay', 'Hạn'), lam = h - Math.floor(truoc || 0), n = lam - nay;
    if (n > k.nhac_truoc_han_hop_dong_ngay) return;
    var noi = gon([chu(d, 'loai'), chu(d, 'noi_dung'), chu(d, 'cong_trinh')].filter(String).join(' '));
    them('HẠN', 2, n, noi + ', ' + (h < nay ? 'ĐÃ HẾT HẠN ' + ngayChu(h) : truoc === null ? 'hết hạn ' + ngayChu(h) + ' (' + con(n) + '), chưa ghi phải làm trước mấy ngày' : 'phải làm trước ' + ngayChu(lam) + ' (' + con(n) + ')'));
  });
  so.viec_giao.forEach(function (d) {
    if (['xong', 'dung'].indexOf(slug(d.trang_thai)) >= 0) return;
    var h = docNgayO(r, d, 'han', 'Việc giao');
    if (h === null) { r.loi.push('Việc giao dòng ' + d._hang + ': chưa có hạn'); return; }
    var n = h - nay, gh = docSoO(r, d, 'so_lan_gia_han', 'Việc giao') || 0;
    if (n <= k.nhac_truoc_ngay) them('VIỆC', 3, n, gon(chu(d, 'noi_dung')) + ' - ' + (chu(d, 'nguoi_lam') || chu(d, 'phong') || 'chưa có người') + ' (' + con(n) + (gh >= 2 ? ', đã gia hạn ' + gh + ' lần' : '') + ')');
  });
  ds.sort(function (a, b) { for (var i = 0; i < 5; i++) if (a[i] !== b[i]) return a[i] - b[i]; return 0; });
  return ds.map(function (x) { return x[5]; });
}

function phanTich(so, nay) {
  var r = {loi: []}, k = caiDat(so.cai_dat, r);
  var ct = so.cong_trinh.map(function (d) { return danhGia(d, k, nay, r); }), t = doTien(so.thu_chi, k, nay, r), viec = lapNhac(so, k, nay, r);
  var loi = r.loi.filter(function (x, i) { return r.loi.indexOf(x) === i; }), m = Math.floor(k.so_viec_toi_da_moi_tin);
  var thu = ['Chủ nhật', 'Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm', 'Thứ Sáu', 'Thứ Bảy'][new Date(nay * 864e5).getUTCDay()];
  var o = [thu + ' ' + ngayChu(nay) + ': ' + (viec.length ? viec.length + ' việc cần xử lý' : 'không có việc đến hạn')];
  viec.slice(0, m).forEach(function (x, i) { o.push((i + 1) + '. ' + x); });
  if (viec.length > m) o.push('Còn ' + (viec.length - m) + ' việc khác trong sổ.');
  o.push('');
  var ten = function (loc) { return ct.filter(loc).map(function (x) { return x.ten; }).join(', '); };
  var dsDo = ten(function (x) { return x.mau === 'ĐỎ'; }), dsCu = ten(function (x) { return x.cu; });
  if (dsDo) o.push('Công trình đỏ: ' + dsDo);
  if (t.thieu !== null) o.push('Tiền: có thể xuống dưới mức tối thiểu từ ' + ngayChu(t.thieu));
  if (t.cu || !t.co) o.push('Số dư tiền chưa cập nhật.');
  if (dsCu) o.push('Số liệu cũ: ' + dsCu);
  if (loi.length) o.push('Sổ có ' + loi.length + ' ô ghi sai, cần sửa.');
  return {tin: o.join('\n').trim().slice(0, 1990), ct: ct, viec: viec, loi: loi};
}
