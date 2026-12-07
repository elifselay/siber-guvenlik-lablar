# Siber Güvenlik Dersi — Haftalık Lab Çalışmaları

**Öğrenci:** Elif Selay Yener — 2322120080
**Ders:** Siber Güvenlik (Samet Gümüş) — İstanbul Esenyurt Üniversitesi, Bilgisayar Mühendisliği

Hafta 3, 5 ve 17.11 denemeleri kendi bilgisayarımda, yalnızca `127.0.0.1` (loopback) üzerinde yapıldı. 01.12 lab'ı derste hocanın laboratuvar sunucusunda yapıldı.

| Lab | Klasör | Ekran görüntüsü |
|---|---|---|
| Hafta 3 — TCP SYN paketleri | `hafta3_syn/` | ![](ekran_goruntuleri/hafta3_syn.png) |
| Hafta 4 — Bash ping scripti | ayrı repo: [siber-guvenlik-hafta4-odevi](https://github.com/elifselay/siber-guvenlik-hafta4-odevi) | |
| Hafta 5 — UDP ile 4000 bayt | `hafta5_udp/` | ![](ekran_goruntuleri/hafta5.png) |
| 17.11 — TCP + JSON sunucu/istemci | `hafta_17-11_tcp_json/` | ![](ekran_goruntuleri/17-11_tcp_json.png) |
| 01.12 — Web açıkları lab'ı (siber_app) | `01-12_web_lab/` | derste çekilen fotoğraflar |

## 01.12 — Web açıkları lab'ı
Derste hocanın laboratuvar sunucusunda (172.16.107.45:9005) yapıldı.
- `2_xss_normal_merhaba.jpg` — XSS normal test: `comment=Merhaba` metin olarak göründü
- `3_xss_html_kalin_yazi.jpg` — `<b>Kalın yazı</b>` girdisi HTML olarak yorumlandı
- `1_xss_alert.jpg` — `<script>alert('XSS Testi')</script>` çalıştı, uyarı penceresi açıldı
- `4_sql_injection.jpg` — `' OR '1'='1` girdisi kullanıcı adı olmadan kayıt döndürdü

## Hafta 3 — SYN paketleri
`syn_flood_lab_demo.py` (hocanın güvenli sürümü) 20 adet TCP SYN paketi üretip `syn_lab_demo.pcap` dosyasına yazar, ağa göndermez.
Wireshark filtresi: `tcp.flags.syn==1 && tcp.flags.ack==0` → 20 paket.

## Hafta 5 — UDP
`udp_alici.py` 5000 numaralı portu dinler, `udp_gonderici.py` 4000 baytlık veri gönderir. Alıcı "4000 bayt" aldığını yazar.
Kayıt: `udp_kayit.pcapng` — filtre `udp.port == 5000`.

## 17.11 — TCP + JSON
`sunucu.py` 6000 numaralı portta bekler; `istemci.py` `{"func":"add","a":5,"b":7}` gönderir, sunucu `{"result": 12}` döner.
Kayıt: `tcp_kayit.pcapng` — filtre `tcp.port == 6000` (SYN, SYN/ACK, ACK, PSH, FIN paketleri görülür).
