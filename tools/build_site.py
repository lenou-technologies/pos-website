import json, sys, datetime, os
root = sys.argv[1]
os.makedirs(root, exist_ok=True)

BG, DEEP, PANEL, PANEL2, BORDER, BORDER2 = '#1E1720', '#140F15', '#2A2129', '#33282F', '#3A2E37', '#43363F'
TEXT, MUTED, GOLD, GREEN, BLUE = '#F4EEE7', '#C9BBC1', '#E0B46E', '#8FD3AE', '#A9C8F5'
WORDMARK = 'assets/logo-wordmark.png'
MARK = 'assets/ln-mark.png'
PAYROLL = 'assets/payroll-ipad.jpg'
BREAK = 'assets/break-room-ipad.jpg'
SUPPORT_PHONE, SUPPORT_TEL = '(855) 536-6824', '+18555366824'
MAILTO = 'mailto:contact@lenouai.com?subject=LeNouPOS%20-%20Get%20Started'

def page(title, body, h, desc="LeNouPOS: salon POS, fair turn list, job alerts, appointments and payroll for nail salons, spas and hair salons."):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://pos.lenouai.com/assets/break-room-ipad.jpg">
<meta name="theme-color" content="{BG}">
<link rel="icon" href="favicon.png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&amp;display=swap">
<style>
html{{scroll-behavior:smooth}}
body{{margin:0;background:{BG}}}
a{{color:{GOLD}}}a:hover{{color:#F6D9AD}}
a:focus-visible,button:focus-visible,summary:focus-visible{{outline:2px solid {GOLD};outline-offset:3px}}
.gal-radio{{position:absolute;opacity:0;width:1px;height:1px}}
.gal-tab{{display:inline-flex;align-items:center;height:44px;padding:0 20px;border-radius:12px;border:1px solid {BORDER2};font-size:16px;font-weight:700;cursor:pointer;color:{TEXT}}}
#gal-en:checked~.gal-tabs label[for=gal-en],#gal-vi:checked~.gal-tabs label[for=gal-vi]{{background:{GOLD};border-color:{GOLD};color:{BG}}}
#gal-en:focus-visible~.gal-tabs label[for=gal-en],#gal-vi:focus-visible~.gal-tabs label[for=gal-vi]{{outline:2px solid {GOLD};outline-offset:3px}}
a.ad{{box-sizing:border-box;flex:0 0 calc((100% - 40px)/3 - .01px)}}
@media (max-width: 960px) {{a.ad{{flex-basis:calc((100% - 20px)/2 - .01px)}}}}
@media (max-width: 640px) {{a.ad{{flex-basis:100%}}}}
#gal-en:checked~.gal-vi,#gal-vi:checked~.gal-en{{display:none !important}}
@media (max-width: 640px) {{
  h1{{font-size:38px !important;line-height:44px !important}}
  h2{{font-size:28px !important;line-height:34px !important}}
}}
</style>
</head>
<body>
<div style="min-height: 100vh; background: {BG}; color: {TEXT}; font-family: Inter, system-ui, sans-serif; display: flex; flex-direction: column">
{body}
</div>
</body>
</html>
'''

def wrap(inner, extra=''):
    return f'<div style="width: 100%; max-width: 1200px; margin: 0 auto; padding: 0 24px; box-sizing: border-box; {extra}">{inner}</div>'

def btn(label, href='#', kind='gold', big=False):
    h = '56px' if big else '48px'
    fs = '18px' if big else '16px'
    if kind == 'gold':
        st = f'background: {GOLD}; color: {BG}; border: 1px solid {GOLD}'
    else:
        st = f'background: transparent; color: {TEXT}; border: 1px solid {BORDER2}'
    return (f'<a href="{href}" style="display: inline-flex; align-items: center; justify-content: center; height: {h}; padding: 0 24px; '
            f'border-radius: 14px; font-size: {fs}; font-weight: 700; text-decoration: none; {st}">{label}</a>')

def nav(active):
    links = ''.join(
        f'<a href="{h}" style="font-size: 16px; font-weight: 600; text-decoration: none; padding: 10px 4px; color: {GOLD if n == active else TEXT}">{n}</a>'
        for n, h in [('Features', 'index.html#features'), ('Pricing', 'pricing.html'), ('Support', 'support.html')])
    return (f'<header style="border-bottom: 1px solid {BORDER}; background: {BG}">'
            + wrap(f'<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 16px 28px; min-height: 80px; padding: 12px 0">'
                   f'<a href="index.html" aria-label="LeNou POS home" style="display: flex; align-items: center"><img src="{WORDMARK}" alt="LeNou POS" style="height: 34px; width: auto"></a>'
                   f'<span style="flex: 1"></span><nav aria-label="Main" style="display: flex; gap: 24px; flex-wrap: wrap">{links}</nav>'
                   + btn('Join the Waiting List', 'waitlist.html') + '</div>')
            + '</header>')

def footer():
    col = lambda head, items: (f'<div style="display: flex; flex-direction: column; gap: 10px; min-width: 160px">'
                               f'<span style="font-size: 13px; font-weight: 800; letter-spacing: 1.2px; color: {MUTED}">{head}</span>'
                               + ''.join(f'<a href="{h}" style="font-size: 15px; color: {TEXT}; text-decoration: none">{i}</a>' for i, h in items) + '</div>')
    return (f'<footer style="margin-top: auto; border-top: 1px solid {BORDER}; background: {DEEP}; padding: 48px 0 32px">'
            + wrap(f'<div style="display: flex; flex-wrap: wrap; gap: 40px; align-items: flex-start">'
                   f'<div style="display: flex; flex-direction: column; gap: 12px; flex: 1; min-width: 260px">'
                   f'<img src="{WORDMARK}" alt="LeNou POS" style="height: 30px; width: auto; align-self: flex-start">'
                   f'<span style="font-size: 15px; color: {MUTED}; line-height: 22px; max-width: 340px">The salon POS for nail salons, spas and hair salons. A product of LeNou Technologies LLC.</span></div>'
                   + col('PRODUCT', [('Features', 'index.html#features'), ('Pricing', 'pricing.html'), ('Join the Waiting List', 'waitlist.html')])
                   + col('HELP', [('Support', 'support.html'), ('Privacy Policy', 'privacy.html'), ('Terms of Service', 'terms.html'), ('Text Message Terms', 'sms-terms.html')])
                   + '</div>'
                   f'<div style="margin-top: 36px; padding-top: 20px; border-top: 1px solid {BORDER}; display: flex; flex-wrap: wrap; gap: 12px; font-size: 14px; color: {MUTED}">'
                   f'<span>© 2026 LeNou Technologies LLC · Oklahoma, USA</span><span style="flex: 1"></span><a href="mailto:contact@lenouai.com" style="color: {MUTED}">contact@lenouai.com</a></div>')
            + '</footer>')

def icon(path, size=26, color=GOLD):
    return (f'<svg aria-hidden="true" style="flex: none" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round">{path}</svg>')

def eyebrow(t, color=GOLD):
    return f'<span style="font-size: 13px; font-weight: 800; letter-spacing: 1.6px; color: {color}">{t}</span>'

def placeholder(label, w, h, radius=28, inner_radius=16):
    return (f'<div style="width: 100%; max-width: {w}px; aspect-ratio: {w}/{h}; box-sizing: border-box; padding: 14px; border-radius: {radius}px; '
            f'background: {DEEP}; border: 1px solid {BORDER2}">'
            f'<div style="width: 100%; height: 100%; border-radius: {inner_radius}px; border: 1px dashed {BORDER2}; background: {PANEL}; display: flex; '
            f'align-items: center; justify-content: center; text-align: center; padding: 16px; box-sizing: border-box; font-size: 15px; color: {MUTED}; line-height: 22px">{label}</div></div>')

def device(img, alt, w=1194, h=834):
    return (f'<div style="width: 100%; box-sizing: border-box; padding: 12px; border-radius: 28px; background: {DEEP}; border: 1px solid {BORDER2}">'
            f'<img src="{img}" alt="{alt}" style="display: block; width: 100%; height: auto; border-radius: 16px"></div>')

files = {}

# ---------------- Home ----------------
hero = (f'<section style="padding: 72px 0 56px">'
        + wrap(f'<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 48px; align-items: center">'
               f'<div style="display: flex; flex-direction: column; gap: 22px">'
               + eyebrow('FOR NAIL SALONS, SPAS AND HAIR SALONS') +
               f'<h1 style="margin: 0; font-size: 56px; line-height: 62px; font-weight: 800; letter-spacing: -1px">Fair turns. Fast checkout. Happy technicians.</h1>'
               f'<p style="margin: 0; font-size: 20px; line-height: 30px; color: {MUTED}">LeNouPOS runs your front desk, turn list, appointments and payroll in one app for iPad and phone. Built by a salon owner and used every day in her own salon.</p>'
               f'<div style="display: flex; flex-wrap: wrap; gap: 12px">' + btn('Join the Waiting List', 'waitlist.html', big=True) + btn('See Pricing', 'pricing.html', kind='outline', big=True) + '</div>'
               f'<span style="font-size: 15px; color: {MUTED}">$199 / month per location · first month free</span></div>'
               + device(BREAK, 'LeNouPOS break-room iPad: salon calendar, technicians ready for a client by turn, and the clock-in QR code')
               + '</div>')
        + '</section>')

strip = (f'<section style="padding: 0 0 56px">'
         + wrap(f'<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 18px 28px; padding: 22px 28px; border-radius: 20px; background: {PANEL}; border: 1px solid {BORDER}">'
                + icon('<rect x="3" y="6" width="18" height="13" rx="2"></rect><path d="M3 10h18M7 15h4"></path>', 32)
                + f'<div style="flex: 1; min-width: 280px; display: flex; flex-direction: column; gap: 4px"><span style="font-size: 19px; font-weight: 800">Keep your card machine</span>'
                f'<span style="font-size: 16px; color: {MUTED}; line-height: 24px">LeNouPOS records each payment: card from the terminal you already have, cash, gift card, points, Zelle, Venmo or Cash App. No new card contract to start.</span></div>'
                + '</div>')
         + '</section>')

feats = [
    ('<path d="M12 3v4M5 8l2 2M19 8l-2 2"></path><rect x="6" y="11" width="12" height="10" rx="2"></rect>', 'Check-In iPad', 'Customers check themselves in with their phone number, pick a service and Any Tech or their favorite technician.'),
    ('<path d="M8 6h13M8 12h13M8 18h13"></path><path d="M3 6h.01M3 12h.01M3 18h.01"></path>', 'Fair Turn List', 'Turns count when the technician accepts the job: by service, by customer or by amount. Late or bonus turns in one tap.'),
    ('<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"></path><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"></path>', 'Job Alerts', 'A new job rings the break-room iPad and every technician’s phone. If nobody accepts, the front desk is told.'),
    ('<rect x="2" y="5" width="20" height="14" rx="2"></rect><path d="M2 10h20"></path>', 'Checkout', 'Cash with change, card, gift card, points, split card, and a pay-by-QR screen for Zelle, Venmo and Cash App.'),
    ('<rect x="3" y="5" width="18" height="16" rx="2"></rect><path d="M16 3v4M8 3v4M3 10h18"></path>', 'Appointments', 'Book by service, then technician or Any Tech. Chairs, beds and closed days are checked for you.'),
    ('<rect x="7" y="2" width="10" height="20" rx="2"></rect><path d="M11 18h2"></path>', 'Technician App', 'Each technician sees only their own jobs, money, schedule and time off. English or Tiếng Việt.'),
    ('<path d="M12 2v20M17 6H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path>', 'Payroll &amp; Paystubs', 'Commission, hourly or daily pay, supply fees and card tips worked out for each pay period. Paystubs go to each phone.'),
    ('<path d="M12 2l2.9 6.3 6.9.7-5.2 4.6 1.5 6.8L12 17l-6.1 3.4 1.5-6.8L2.2 9l6.9-.7z"></path>', 'Memberships &amp; Gift Cards', 'VIP plans with included services and a signed agreement. Keep your current member cards and gift cards.'),
    ('<path d="M3 3v18h18"></path><path d="M7 15l4-4 3 3 5-6"></path>', 'End of Day', 'Blind cash count by shift, card batch, ticket check and sales by technician, ready for your accountant.'),
]
fcards = ''.join(
    f'<article style="background: {PANEL}; border: 1px solid {BORDER}; border-radius: 20px; padding: 26px; display: flex; flex-direction: column; gap: 12px">'
    f'<span style="width: 52px; height: 52px; border-radius: 14px; background: {PANEL2}; display: flex; align-items: center; justify-content: center">{icon(p)}</span>'
    f'<h3 style="margin: 0; font-size: 21px; font-weight: 800">{t}</h3><p style="margin: 0; font-size: 16px; line-height: 25px; color: {MUTED}">{d}</p></article>'
    for p, t, d in feats)
features = (f'<section id="features" style="padding: 56px 0; background: {DEEP}">'
            + wrap(f'<div style="display: flex; flex-direction: column; gap: 12px; margin-bottom: 36px; max-width: 760px">' + eyebrow('FEATURES') +
                   f'<h2 style="margin: 0; font-size: 40px; line-height: 48px; font-weight: 800">Everything the front desk needs, nothing it doesn’t</h2></div>'
                   f'<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px">{fcards}</div>'
                   f'<p style="margin: 28px 0 0; font-size: 16px; color: {MUTED}">Also: stations and rooms, add-on services, customer notes, no-show rules, time clock with QR, supplies and loss report.</p>')
            + '</section>')

# Ad pictures (owner 15/12/2026): the same pictures in English and Tiếng Việt, a tab to switch.
ADS_EN = [
    ('en-1-caller-id', 'Know who is calling before you say hello: the customer’s name, VIP mark and last visits show on the POS when the salon phone rings. New numbers can be booked at once, and customers can text the salon’s own number.'),
    ('en-2-supplies', 'Every liner, every glove, counted: finishing a pedicure takes its supplies out of stock, and the Supplies page shows what is in stock, used this month and bought this month.'),
    ('en-3-tech-app', 'Give every tech their own app: new jobs ring their phone, with paystubs, added services, time off requests, client feedback and salon news in one place.'),
    ('en-8-work-performance', 'See who is doing great work: the Work Performance page ranks each technician by a score out of 100 from punctuality, days off, returning clients, reviews and complaints. Technicians see only their own numbers on their phone.'),
    ('en-4-customer-app', 'Your whole salon in their pocket: the MyLeNou customer app for points, balance, bookings, check-in by scan, e-gifts, paying in the app and the salon’s products.'),
    ('en-5-call-techs', 'Retire the pagers and walkie-talkies: the front desk assigns a job and the technician’s phone rings; guests and technicians can call the front desk with one tap.'),
    ('en-6-new-salon', 'Opening a salon? LeNou helps with the POS, the phone line, card rates, printing, TV ads and an opening-day checklist.'),
]
ADS_VI = [
    ('vi-1-goi-hien-ten', 'Chuông vừa reo, đã biết ai gọi: tên khách, dấu VIP và các lần làm trước hiện ngay trên POS khi điện thoại tiệm reo. Số mới lưu hẹn luôn, và nhắn tin với khách bằng chính số phone tiệm.'),
    ('vi-2-supplies', 'Supplies dùng bao nhiêu, POS đếm hết: làm xong một bộ pedicure là kho tự trừ, trang Supplies cho biết còn bao nhiêu, dùng bao nhiêu và mua bao nhiêu trong tháng.'),
    ('vi-3-app-tho', 'App riêng cho thợ: tới turn là máy thợ reo, có phiếu lương, tự thêm dịch vụ, xin ngày nghỉ, feedback của khách và thông báo của chủ.'),
    ('vi-8-work-performance', 'Thợ nào làm tốt, nhìn là biết: trang Work Performance chấm điểm từng thợ trên 100 theo giờ giấc, ngày nghỉ, khách quay lại, đánh giá và phàn nàn. Thợ chỉ thấy số của mình trên phone.'),
    ('vi-4-app-khach', 'Cả tiệm nằm gọn trong phone của khách: app MyLeNou có điểm thưởng, số dư, đặt lịch, quét mã check-in, mua gift online, trả tiền bằng app và sản phẩm của tiệm.'),
    ('vi-5-goi-tho', 'Bỏ pager, bỏ luôn bộ đàm: front desk giao việc là phone của thợ reo; khách và thợ cần giúp chỉ cần bấm app là manager tới.'),
    ('vi-6-mo-tiem-moi', 'Sắp mở tiệm? LeNou lo cùng bạn: POS, số phone tiệm, phí cà thẻ, in ấn, TV quảng cáo và checklist ngày khai trương.'),
]
def ad_grid(ads, cls, lang):
    cards = ''.join(f'<a href="assets/ads/{f}.jpg" class="ad" style="display: block; border-radius: 18px; overflow: hidden; border: 1px solid {BORDER}; background: {PANEL}">'
                    f'<img src="assets/ads/{f}.jpg" alt="{alt}" width="1080" height="1350" loading="lazy" style="display: block; width: 100%; height: auto"></a>'
                    for f, alt in ads)
    return f'<div class="{cls}" lang="{lang}" style="display: flex; flex-wrap: wrap; justify-content: center; gap: 20px">{cards}</div>'
# The whole front desk (owner 15/12/2026): a wide card above the other pictures, in the same language tab.
def desk_card(cls, lang, img, alt, title, text, points):
    rows = ''.join(f'<li style="display: flex; gap: 12px; align-items: flex-start; font-size: 18px; line-height: 28px">{icon('<path d="M20 6 9 17l-5-5"></path>', 24, GREEN)}<span>{x}</span></li>' for x in points)
    return (f'<div class="{cls}" lang="{lang}" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); gap: 28px 48px; align-items: center; margin-bottom: 20px; padding: 24px; border-radius: 24px; border: 1px solid {BORDER}; background: {PANEL}">'
            f'<a href="assets/ads/{img}.jpg" style="display: block; border-radius: 18px; overflow: hidden"><img src="assets/ads/{img}.jpg" alt="{alt}" width="1080" height="1350" loading="lazy" style="display: block; width: 100%; height: auto"></a>'
            f'<div style="display: flex; flex-direction: column; gap: 20px"><h3 style="margin: 0; font-size: 34px; line-height: 42px; font-weight: 800; text-wrap: balance">{title}</h3>'
            f'<p style="margin: 0; font-size: 18px; line-height: 28px; color: {MUTED}">{text}</p>'
            f'<ul style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 14px">{rows}</ul></div></div>')

desk = (desk_card('gal-en', 'en', 'en-7-front-desk-system',
                  'One app runs your whole front desk: LeNouPOS on an iPad stand with a cash drawer, card machine, receipt printer and scanner.',
                  'Start with the iPad you have', 'You don’t need a whole new counter to run LeNouPOS.',
                  ['All you need is an iPad for the front desk', 'Card payments stay on your own card machine', 'Add a receipt printer, cash drawer or scanner when you are ready'])
        + desk_card('gal-vi', 'vi', 'vi-7-ca-quay-tiem',
                  'Một app chạy cả quầy tiệm: LeNouPOS trên iPad có chân đế, cùng ngăn kéo tiền, máy cà thẻ, máy in và máy scan.',
                  'Bắt đầu với iPad tiệm đang có', 'Không cần thay cả quầy mới dùng được LeNouPOS.',
                  ['Chỉ cần một iPad ở quầy', 'Cà thẻ vẫn trên máy tiệm đang dùng', 'Máy in, ngăn kéo tiền và máy scan thêm sau cũng được']))

gallery = (f'<section id="pictures" style="padding: 72px 0 24px">'
           + wrap(f'<div style="display: flex; flex-direction: column; gap: 12px; margin-bottom: 24px; max-width: 760px">' + eyebrow('SEE IT IN ACTION') +
                  f'<h2 style="margin: 0; font-size: 40px; line-height: 48px; font-weight: 800">LeNouPOS at a glance</h2>'
                  f'<p style="margin: 0; font-size: 18px; line-height: 28px; color: {MUTED}">In English or Tiếng Việt. Tap a picture to see it full size.</p></div>'
                  '<input type="radio" name="gal-lang" id="gal-en" class="gal-radio" checked><input type="radio" name="gal-lang" id="gal-vi" class="gal-radio">'
                  '<div class="gal-tabs" role="group" aria-label="Language of the pictures" style="display: flex; gap: 10px; margin-bottom: 24px">'
                  '<label for="gal-en" class="gal-tab">English</label><label for="gal-vi" class="gal-tab" lang="vi">Tiếng Việt</label></div>'
                  + desk + ad_grid(ADS_EN, 'gal-en', 'en') + ad_grid(ADS_VI, 'gal-vi', 'vi'))
           + '</section>')

steps = [('1', 'Check In', 'The customer checks in on the iPad or at the desk.'),
         ('2', 'Assign', 'Pick the service. The next technician by turn is chosen for you.'),
         ('3', 'Accept', 'The technician taps Accept on their phone or the break-room iPad.'),
         ('4', 'Check Out', 'Tips are split by amount; points are added for the customer.'),
         ('5', 'Close Day', 'Count cash, check cards, and you are done.')]
scards = ''.join(
    f'<li style="list-style: none; background: {PANEL}; border: 1px solid {BORDER}; border-radius: 18px; padding: 22px; display: flex; flex-direction: column; gap: 10px">'
    f'<span style="width: 40px; height: 40px; border-radius: 20px; background: {GOLD}; color: {BG}; font-size: 18px; font-weight: 800; display: flex; align-items: center; justify-content: center">{n}</span>'
    f'<span style="font-size: 19px; font-weight: 800">{t}</span><span style="font-size: 15px; line-height: 23px; color: {MUTED}">{d}</span></li>'
    for n, t, d in steps)
flow = (f'<section style="padding: 72px 0">'
        + wrap(f'<div style="display: flex; flex-direction: column; gap: 12px; margin-bottom: 32px">' + eyebrow('A DAY IN THE SALON') +
               f'<h2 style="margin: 0; font-size: 40px; line-height: 48px; font-weight: 800">From walk-in to paid in five taps</h2></div>'
               f'<ol style="margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 16px">{scards}</ol>')
        + '</section>')

def split(eb, title, text, bullets, visual, reverse=False):
    lis = ''.join(f'<li style="display: flex; gap: 12px; align-items: flex-start; font-size: 17px; line-height: 26px">'
                  f'{icon("<path d=\"M20 6 9 17l-5-5\"></path>", 22, GREEN)}<span>{b}</span></li>' for b in bullets)
    txt = (f'<div style="display: flex; flex-direction: column; gap: 16px">' + eyebrow(eb) +
           f'<h2 style="margin: 0; font-size: 38px; line-height: 46px; font-weight: 800">{title}</h2>'
           f'<p style="margin: 0; font-size: 18px; line-height: 28px; color: {MUTED}">{text}</p>'
           f'<ul style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 10px">{lis}</ul></div>')
    a, b = (visual, txt) if reverse else (txt, visual)
    return (f'<section style="padding: 56px 0">'
            + wrap(f'<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 56px; align-items: center">{a}{b}</div>')
            + '</section>')

tech = split('TECHNICIAN APP', 'Your team sees their own work and pay',
             'One app for everyone. Technicians, receptionists and other staff sign in on their own phone and see only what is theirs.',
             ['New jobs ring the phone; accept in one tap', 'Today’s turns, services, tips and pay period totals',
              'Schedule, time off requests and announcements', 'English or Tiếng Việt, chosen by each person'],
             f'<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 16px">'
             + ''.join(f'<div style="background: {PANEL}; border: 1px solid {BORDER}; border-radius: 18px; padding: 22px; display: flex; flex-direction: column; gap: 8px">{icon(p)}<span style="font-size: 18px; font-weight: 800">{t}</span><span style="font-size: 15px; line-height: 23px; color: {MUTED}">{d}</span></div>'
                       for p, t, d in [
                           ('<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"></path><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"></path>', 'Job alerts', 'Accept a new job right from the phone.'),
                           ('<path d="M12 2v20M17 6H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path>', 'My pay', 'Turns, services, tips and pay period totals.'),
                           ('<rect x="3" y="5" width="18" height="16" rx="2"></rect><path d="M16 3v4M8 3v4M3 10h18"></path>', 'Schedule', 'Hours, time off requests and announcements.'),
                           ('<rect x="4" y="4" width="16" height="16" rx="2"></rect><path d="M9 9h.01M15 9h.01M9 15h6"></path>', 'Clock in by QR', 'Scan the code on the break-room iPad.'),
                       ])
             + '</div>', reverse=True)
pay = split('PAYROLL', 'Payroll your accountant will thank you for',
            'Pay is worked out on the server from paid tickets and the time clock, rounded once, so every number matches.',
            ['Commission, hourly, daily, or both', 'Supply fee taken before commission, never below $0',
             'Card tips paid out; cash tips listed as already received', 'Upload your CPA’s paystub PDF and send each page to the right phone'],
            device(PAYROLL, 'LeNouPOS Staff and Payroll screen on iPad, demo salon'))

built = (f'<section style="padding: 56px 0">'
         + wrap(f'<div style="display: flex; flex-wrap: wrap; gap: 32px; align-items: center; padding: 40px; border-radius: 24px; background: {PANEL}; border: 1px solid {BORDER}">'
                f'<img src="{MARK}" alt="" style="width: 96px; height: 96px">'
                f'<div style="flex: 1; min-width: 300px; display: flex; flex-direction: column; gap: 10px">'
                f'<h2 style="margin: 0; font-size: 30px; line-height: 38px; font-weight: 800">Built in a real salon</h2>'
                f'<p style="margin: 0; font-size: 18px; line-height: 28px; color: {MUTED}">LeNouPOS is made by the owner of Le Nourish Head Spa &amp; Nail Care in Edmond, Oklahoma, and tested at her front desk every day. Every rule in the app, from turns to tips, comes from how a busy salon really works.</p></div></div>')
         + '</section>')

cta = (f'<section style="padding: 64px 0 80px">'
       + wrap(f'<div style="display: flex; flex-direction: column; align-items: center; text-align: center; gap: 18px">'
              f'<h2 style="margin: 0; font-size: 44px; line-height: 52px; font-weight: 800">Ready for a calmer front desk?</h2>'
              f'<p style="margin: 0; font-size: 19px; line-height: 28px; color: {MUTED}; max-width: 640px">First month free, then $199 a month per location. We set up your services, staff and stations with you.</p>'
              f'<div style="display: flex; flex-wrap: wrap; gap: 12px; justify-content: center">' + btn('Join the Waiting List', 'waitlist.html', big=True) + btn('Talk to Us', MAILTO, kind='outline', big=True) + '</div></div>')
       + '</section>')

files['index.html'] = page('LeNouPOS · Salon POS for Nail Salons, Spas and Hair Salons', nav('Features') + hero + strip + features + gallery + flow + tech + pay + built + cta + footer(), 4700)

# ---------------- Pricing + Sign up ----------------
inc = ['Front desk, check-in iPad and break-room iPad', 'Technician app for every staff member',
       'Appointments, turn list and job alerts', 'Checkout, gift cards, points and memberships',
       'Payroll, paystubs, End of Day and reports', 'Unlimited staff and devices', 'Up to 1,000 text messages a month (reminders and e-gifts, coming soon); then $25 for each extra 1,000', 'Updates and support included',
       'Help moving customers, points and gift cards from your old POS']
incl = ''.join(f'<li style="display: flex; gap: 12px; align-items: flex-start; font-size: 17px; line-height: 26px">'
               f'{icon("<path d=\"M20 6 9 17l-5-5\"></path>", 22, GREEN)}<span>{i}</span></li>' for i in inc)
price_card = (f'<div style="background: {PANEL}; border: 1px solid {GOLD}; border-radius: 24px; padding: 36px; display: flex; flex-direction: column; gap: 20px">'
              + eyebrow('LENOUPOS') +
              f'<div style="display: flex; align-items: baseline; gap: 8px"><span style="font-size: 72px; line-height: 76px; font-weight: 800">$199</span>'
              f'<span style="font-size: 20px; color: {MUTED}">/ month per location</span></div>'
              f'<span style="font-size: 16px; color: {MUTED}; line-height: 24px">First month free. One-time $150 setup fee, paid at sign-up. Billed monthly, cancel any time.</span>'
              f'<ul style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 12px">{incl}</ul>'
              f'<div style="padding: 16px 18px; border-radius: 14px; background: {PANEL2}; font-size: 15px; line-height: 23px; color: {MUTED}">'
              f'Card payments stay on your own card terminal and merchant account. LeNouPOS does not charge a fee per payment.</div>'
              + f'<a href="waitlist.html" style="display: flex; align-items: center; justify-content: center; height: 56px; border-radius: 14px; background: {GOLD}; color: {BG}; font-size: 18px; font-weight: 800; text-decoration: none">Join the Waiting List</a></div>')

# LeNouPOS + Phone (owner 17/12/2026: two plans; shown as Coming Soon until the
# lawyer confirms LeNou's duties as a phone provider).
phone_inc = ['Business phone line for your salon', '1 cordless phone set, lent to you',
             '2,000 call minutes a month; then $25 for each extra 1,000',
             'Caller ID on the front desk iPad: who is calling, last visit and points',
             'Hold music, a menu (hours, address, prices) and voicemail',
             'Two-way texts with your guests at the front desk']
phone_incl = ''.join(f'<li style="display: flex; gap: 12px; align-items: flex-start; font-size: 17px; line-height: 26px">'
                     f'{icon("<path d=\"M20 6 9 17l-5-5\"></path>", 22, GREEN)}<span>{i}</span></li>' for i in phone_inc)
phone_card = (f'<div style="background: {PANEL}; border: 1px solid {BORDER}; border-radius: 24px; padding: 36px; display: flex; flex-direction: column; gap: 20px">'
              f'<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 12px">' + eyebrow('LENOUPOS + PHONE') +
              f'<span style="font-size: 12px; font-weight: 800; letter-spacing: 1.2px; color: {BG}; background: {GOLD}; border-radius: 999px; padding: 5px 12px">COMING SOON</span></div>'
              f'<div style="display: flex; align-items: baseline; gap: 8px"><span style="font-size: 72px; line-height: 76px; font-weight: 800">$249</span>'
              f'<span style="font-size: 20px; color: {MUTED}">/ month per location</span></div>'
              f'<span style="font-size: 16px; color: {MUTED}; line-height: 24px">First month free. One-time $250 setup fee. Billed monthly, cancel any time.</span>'
              f'<span style="font-size: 17px; font-weight: 700">Everything in LeNouPOS, plus:</span>'
              f'<ul style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 12px">{phone_incl}</ul>'
              f'<div style="padding: 16px 18px; border-radius: 14px; background: {PANEL2}; font-size: 15px; line-height: 23px; color: {MUTED}">'
              f'More phones $10 a month each. Phones are lent and returned when the plan ends; if not returned, $185 for the phone set and $75 for each extra phone.</div>'
              f'<a href="waitlist.html" style="display: flex; align-items: center; justify-content: center; height: 56px; border-radius: 14px; background: {GOLD}; color: {BG}; font-size: 18px; font-weight: 800; text-decoration: none">Join the Waiting List</a></div>')

def field(label, ph_id, kind='text', full=False, hint=''):
    span = 'grid-column: 1 / -1;' if full else ''
    h = f'<span style="font-size: 13px; color: {MUTED}">{hint}</span>' if hint else ''
    return (f'<div style="display: flex; flex-direction: column; gap: 8px; {span}">'
            f'<label for="{ph_id}" style="font-size: 15px; font-weight: 700">{label}</label>'
            f'<input id="{ph_id}" type="{kind}" style="height: 52px; box-sizing: border-box; padding: 0 16px; border-radius: 12px; border: 1px solid {BORDER2}; '
            f'background: {DEEP}; color: {TEXT}; font-size: 17px; font-family: inherit">{h}</div>')

def choice(label, opts, sel):
    o = ''.join(f'<button type="button" style="height: 48px; padding: 0 18px; border-radius: 12px; font-size: 16px; font-weight: 700; font-family: inherit; '
                f'border: 1px solid {GOLD if x == sel else BORDER2}; background: {"#3A2D22" if x == sel else DEEP}; color: {GOLD if x == sel else TEXT}">{x}</button>'
                for x in opts)
    return (f'<fieldset style="grid-column: 1 / -1; margin: 0; padding: 0; border: 0; display: flex; flex-direction: column; gap: 8px">'
            f'<legend style="font-size: 15px; font-weight: 700; margin-bottom: 8px">{label}</legend>'
            f'<div style="display: flex; flex-wrap: wrap; gap: 10px">{o}</div></fieldset>')

steps_gs = [('Join the waiting list', 'Tell us your salon, your name and your phone number. It takes one minute and costs nothing.'),
            ('We call you', 'We help a few salons at a time. When it is your turn, we answer your questions and show you LeNouPOS. If you like it, we send a secure sign-up link to pay the setup fee.'),
            ('We set you up together', 'Services, staff, stations and your old POS data. Your first month is free.')]
form = (f'<section id="get-started" aria-label="Get started" style="background: {PANEL}; border: 1px solid {BORDER}; border-radius: 24px; padding: 36px; display: flex; flex-direction: column; gap: 22px">'
        f'<div style="display: flex; flex-direction: column; gap: 8px"><h2 style="margin: 0; font-size: 30px; font-weight: 800">Get Started</h2>'
        f'<p style="margin: 0; font-size: 16px; line-height: 24px; color: {MUTED}">Three easy steps. A real person who works in a salon helps you the whole way.</p></div>'
        f'<ol style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 14px">'
        + ''.join(f'<li style="display: flex; gap: 14px; align-items: flex-start"><span style="flex: none; width: 36px; height: 36px; border-radius: 18px; background: {GOLD}; color: {BG}; font-weight: 800; display: flex; align-items: center; justify-content: center">{n}</span>'
                  f'<span style="display: flex; flex-direction: column; gap: 4px"><span style="font-size: 18px; font-weight: 800">{t}</span><span style="font-size: 15px; line-height: 23px; color: {MUTED}">{d}</span></span></li>'
                  for n, (t, d) in enumerate(steps_gs, 1))
        + '</ol>'
        + f'<a href="waitlist.html" style="display: flex; align-items: center; justify-content: center; height: 56px; border-radius: 14px; background: {GOLD}; color: {BG}; font-size: 18px; font-weight: 800; text-decoration: none">Join the Waiting List</a>'
        f'<span style="font-size: 14px; color: {MUTED}; text-align: center">Nothing to pay now. Questions? contact@lenouai.com · See our <a href="terms.html">Terms of Service</a> and <a href="privacy.html">Privacy Policy</a>.</span></section>')

faq_items = [
    ('Do I need a new card machine?', 'No. Keep your current terminal and merchant account. The front desk enters the card amount in LeNouPOS.'),
    ('Which devices does it run on?', 'iPad for the front desk, check-in and break room; iPhone or Android phones for staff.'),
    ('Can I keep my member cards and gift cards?', 'Yes. Your current card numbers keep working, and we help import balances and points from your old POS.'),
    ('How do I pay?', 'Joining the waiting list is free. When we set up your salon, you pay by a secure link on our website, not in the app.'),
    ('How long is the wait?', 'We set up a few salons at a time so each one gets real help. We call in the order salons join.'),
    ("Can I keep my salon's phone number?", 'Yes. With LeNouPOS + Phone we move your current number to LeNou, and it stays yours: if you ever leave, we release it to your new phone company.'),
    ('Will 1,000 texts be enough?', 'For most salons, yes. Texts are used mainly for first-time guests. When our customer app launches, regular guests get their reminders in the app instead of by text.'),
]
faq = ''.join(f'<details style="background: {PANEL}; border: 1px solid {BORDER}; border-radius: 16px; padding: 18px 22px">'
              f'<summary style="font-size: 18px; font-weight: 700; cursor: pointer">{q}</summary>'
              f'<p style="margin: 12px 0 0; font-size: 16px; line-height: 25px; color: {MUTED}">{a}</p></details>' for q, a in faq_items)

pricing = (f'<section style="padding: 64px 0 24px">'
           + wrap(f'<div style="display: flex; flex-direction: column; gap: 12px; align-items: center; text-align: center; margin-bottom: 40px">' + eyebrow('PRICING') +
                  f'<h1 style="margin: 0; font-size: 52px; line-height: 60px; font-weight: 800">Simple price. No surprises.</h1>'
                  f'<p style="margin: 0; font-size: 19px; color: {MUTED}">Two plans with every feature, for salons of every size.</p></div>'
                  f'<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(360px, 100%), 1fr)); gap: 28px; align-items: start">{price_card}{phone_card}</div>'
                  f'<p style="margin: 24px 0 40px; text-align: center; font-size: 16px; color: {MUTED}">Both plans: first month free · cancel any time · unlimited staff and devices · up to 1,000 texts a month.</p>'
                  f'<div style="max-width: 720px; margin: 0 auto">{form}</div>')
           + '</section>'
           + f'<section style="padding: 48px 0 80px">'
           + wrap(f'<h2 style="margin: 0 0 20px; font-size: 32px; font-weight: 800">Questions</h2><div style="display: flex; flex-direction: column; gap: 12px">{faq}</div>')
           + '</section>')
files['pricing.html'] = page('Pricing · LeNouPOS', nav('Pricing') + pricing + footer(), 2300)

# ---------------- Support ----------------
contact = lambda ic, t, v, s: (f'<div style="background: {PANEL}; border: 1px solid {BORDER}; border-radius: 20px; padding: 26px; display: flex; flex-direction: column; gap: 10px">'
                               f'{icon(ic, 30)}<span style="font-size: 20px; font-weight: 800">{t}</span>'
                               f'<span style="font-size: 18px; color: {GOLD}; font-weight: 700">{v}</span><span style="font-size: 15px; line-height: 23px; color: {MUTED}">{s}</span></div>')
sfaq = [
    ('I forgot my password.', 'On the sign-in screen tap Forgot Password and follow the email. Staff PINs are reset by the salon owner in Staff.'),
    ('A technician’s phone does not ring for new jobs.', 'Check that notifications are on for LeNouPOS in the phone’s Settings, and that the technician is clocked in.'),
    ('How do I add a new iPad?', 'Sign in with the device account, then pick Front Desk, Check-In or Break Room on the Set Up This iPad screen.'),
    ('How do I get my data or close my account?', 'Email us from the owner’s email address. We send your data export and delete your account as described in our Privacy Policy.'),
    ('A customer wants their information deleted.', 'Email us with the salon name. Customer records belong to the salon; we delete them when the salon asks.'),
]
sfaqh = ''.join(f'<details style="background: {PANEL}; border: 1px solid {BORDER}; border-radius: 16px; padding: 18px 22px">'
                f'<summary style="font-size: 18px; font-weight: 700; cursor: pointer">{q}</summary>'
                f'<p style="margin: 12px 0 0; font-size: 16px; line-height: 25px; color: {MUTED}">{a}</p></details>' for q, a in sfaq)
support = (f'<section style="padding: 64px 0 80px">'
           + wrap(f'<div style="display: flex; flex-direction: column; gap: 12px; margin-bottom: 36px">' + eyebrow('SUPPORT') +
                  f'<h1 style="margin: 0; font-size: 52px; line-height: 60px; font-weight: 800">How can we help?</h1>'
                  f'<p style="margin: 0; font-size: 19px; color: {MUTED}">Real people who work in a salon answer every message.</p></div>'
                  f'<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px; margin-bottom: 48px; max-width: 1100px">'
                  + contact('<rect x="2" y="4" width="20" height="16" rx="2"></rect><path d="m22 7-10 7L2 7"></path>', 'Email', '<a href="mailto:contact@lenouai.com" style="color: inherit">contact@lenouai.com</a>', 'We usually answer within one business day.')
                  + contact('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"></path>', 'Call or Text', f'<a href="tel:{SUPPORT_TEL}" style="color: inherit">{SUPPORT_PHONE}</a>',
                            'For salon owners and staff using LeNouPOS. Text us your question and we text you back. '
                            'By texting this number you agree to get text replies from LeNou Support about your request. Msg frequency varies. Msg &amp; data rates may apply. '
                            'Reply STOP to opt out, HELP for help. <a href="sms-terms.html">Text Message Terms</a> · <a href="privacy.html">Privacy Policy</a>.')
                  + contact('<path d="M3 10.5 12 4l9 6.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"></path>', 'Mail', 'LeNou Technologies LLC', '2532 Woods Edge Dr., Edmond, OK 73034')
                  + '</div>'
                  f'<h2 style="margin: 0 0 20px; font-size: 32px; font-weight: 800">Common questions</h2><div style="display: flex; flex-direction: column; gap: 12px">{sfaqh}</div>')
           + '</section>')
files['support.html'] = page('Support · LeNouPOS', nav('Support') + support + footer(), 1700)

# ---------------- Legal (Privacy, Terms) ----------------
def legal(title, updated, sections):
    toc = ''.join(f'<li><a href="#s{i}" style="font-size: 15px; text-decoration: none; color: {TEXT}">{h}</a></li>' for i, (h, _) in enumerate(sections, 1))
    body = ''.join(f'<section id="s{i}" style="display: flex; flex-direction: column; gap: 10px">'
                   f'<h2 style="margin: 0; font-size: 24px; font-weight: 800">{i}. {h}</h2>'
                   + ''.join(f'<p style="margin: 0; font-size: 17px; line-height: 28px; color: {MUTED}">{p}</p>' for p in ps) + '</section>'
                   for i, (h, ps) in enumerate(sections, 1))
    return (f'<section style="padding: 56px 0 80px">'
            + wrap(f'<div style="display: flex; flex-direction: column; gap: 10px; margin-bottom: 32px">'
                   f'<h1 style="margin: 0; font-size: 48px; line-height: 56px; font-weight: 800">{title}</h1>'
                   f'<span style="font-size: 16px; color: {MUTED}">Last updated: {updated}</span></div>'
                   f'<div style="display: flex; flex-wrap: wrap; gap: 48px; align-items: flex-start">'
                   f'<nav aria-label="On this page" style="flex: 0 1 260px; min-width: 220px; padding: 22px; border-radius: 18px; background: {PANEL}; border: 1px solid {BORDER}">'
                   f'<span style="display: block; margin-bottom: 12px">{eyebrow("ON THIS PAGE", MUTED)}</span>'
                   f'<ol style="margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 10px">{toc}</ol></nav>'
                   f'<div style="flex: 1 1 560px; max-width: 760px; display: flex; flex-direction: column; gap: 32px">{body}</div></div>')
            + '</section>')

privacy = [
    ('Who we are', ['LeNouPOS is made by LeNou Technologies LLC, Oklahoma, USA. This policy covers the LeNouPOS app and pos.lenouai.com.']),
    ('What we collect', ['Salon and staff accounts: names, email, phone, role, schedule, time clock and pay setup.',
                         'Customer records the salon enters: name, phone, birthday (month and day), visits, points, gift card and membership details, and notes.',
                         'Sales records: tickets, services, payments recorded, tips and discounts. We do not store card numbers.',
                         'Waiting list: the salon name, your name, phone, email, city and what you tell us when you join the waiting list on this website.',
                         'Diagnostics: crash reports and app performance, without customer names, phone numbers or notes.']),
    ('How we use it', ['To run the app for the salon, keep records accurate, send job alerts and paystubs, give support, and keep the service secure. We use the waiting list only to call or email you about LeNouPOS. We do not sell personal information and we do not use it for ads.']),
    ('Customer data belongs to the salon', ['Each salon controls its own customer records. A customer who wants their data changed or deleted can ask the salon or email us.']),
    ('Who we share with', ['Only service providers that help us run LeNouPOS: database and hosting, crash reporting, app updates and push notifications, and text messages when the salon turns them on. They may use the data only for us.']),
    ('Text messages', ['When you text LeNou Support, we use your phone number and messages only to answer you. Reply STOP to stop our texts at any time. '
                       'No mobile information will be shared with third parties or affiliates for marketing or promotional purposes. '
                       'All the above categories exclude text messaging originator opt-in data and consent; this information will not be shared with any third parties.']),
    ('How long we keep it', ['While the salon’s account is active, and then as long as the law requires for tax and payroll records. A salon can ask for an export and deletion when it leaves. Waiting list details: until you ask us to remove them (contact@lenouai.com).']),
    ('Security', ['Each salon’s data is kept separate. Staff see only what their role allows; technicians never see customers’ phone numbers.']),
    ('Children', ['LeNouPOS is a business app and is not meant for children under 13.']),
    ('Contact', ['contact@lenouai.com · LeNou Technologies LLC, 2532 Woods Edge Dr., Edmond, OK 73034']),
]
files['privacy.html'] = page('Privacy Policy · LeNouPOS', nav('') + legal('Privacy Policy', 'December 16, 2026', privacy) + footer(), 2300)

terms = [
    ('Your account', ['The salon owner signs up on this website and is responsible for the staff accounts and devices they add.']),
    ('Price and billing', ['First month free, then $199 per month per location, plus a one-time $150 setup fee paid at sign-up, billed on this website. Includes up to 1,000 text messages a month; each extra 1,000 texts (or part of 1,000) is $25. Cancel any time; the service stays on until the end of the month you paid for. Fees already paid, including the setup fee, are not refunded unless the law requires it.']),
    ('Card payments', ['LeNouPOS records payments; it does not process cards. Card payments stay with your own terminal and merchant account.']),
    ('Your data', ['You own your salon’s data. You can ask for an export at any time. See our Privacy Policy.']),
    ('Acceptable use', ['Don’t misuse the service, try to reach other salons’ data, or use it against the law.']),
    ('Availability and changes', ['We work to keep LeNouPOS available and may update it. We will tell you before a change that affects your price.']),
    ('Limits of liability', ['LeNouPOS is provided as is. Please keep your own records too (for example your card terminal reports). To the extent the law allows, LeNou Technologies LLC is not liable for indirect or lost-profit damages, and its total liability is limited to the fees you paid in the 12 months before the claim.']),
    ('Governing law', ['These terms are governed by the laws of the State of Oklahoma, USA.']),
    ('Contact', ['contact@lenouai.com · LeNou Technologies LLC, 2532 Woods Edge Dr., Edmond, OK 73034']),
]
sms_terms = [
    ('The program', ['LeNou Support Text Messages are sent by LeNou Technologies LLC, the maker of LeNouPOS, from ' + SUPPORT_PHONE + '. '
                     'They are for salon owners and salon staff who use LeNouPOS and want help by text.']),
    ('What we text', ['Replies to the questions you send us.',
                      'Follow-ups on a question you texted us, for example "Your iPad setup is fixed. Please restart the app."',
                      'We never send marketing or advertising texts from this number.']),
    ('How you agree', ['Salon owners and staff who use LeNouPOS agree by texting us first at ' + SUPPORT_PHONE + '. That is the only way to join: we never start a text conversation with someone who has not texted us. '
                       'Texting us is optional: you can always reach us by phone or email at contact@lenouai.com instead. '
                       'Agreeing is never a condition of buying or using LeNouPOS.']),
    ('How often', ['Message frequency varies with your support requests. Message and data rates may apply.']),
    ('Stop or get help', ['Reply STOP at any time to stop our texts. We send one last text to confirm, and then no more texts unless you text us again. '
                          'Reply HELP for help, or email contact@lenouai.com.']),
    ('Carriers', ['Mobile carriers are not liable for delayed or undelivered messages.']),
    ('Your privacy', ['We use your phone number and messages only to answer you. No mobile information will be shared with third parties or affiliates for marketing or promotional purposes. '
                      'All the above categories exclude text messaging originator opt-in data and consent; this information will not be shared with any third parties. '
                      'See our <a href="privacy.html">Privacy Policy</a>.']),
    ('Contact', ['contact@lenouai.com · ' + SUPPORT_PHONE + ' · LeNou Technologies LLC, 2532 Woods Edge Dr., Edmond, OK 73034']),
]
files['sms-terms.html'] = page('Text Message Terms · LeNouPOS', nav('') + legal('LeNou Support Text Message Terms', 'December 3, 2026', sms_terms) + footer(), 1900)

files['terms.html'] = page('Terms of Service · LeNouPOS', nav('') + legal('Terms of Service', 'November 18, 2026', terms) + footer(), 1900)

# ---------------- Waiting list (owner decision 16/12/2026) ----------------
# English / Tiếng Việt on one page; waitlist.html?vi opens in Vietnamese (the link for Facebook).
# The form goes to the Edge Function lenou-billing (action "waitlist", lenoupos SQL 187). No key, nothing paid.
WAIT_FN = 'https://hhjcidzrkfreuncxxrvh.supabase.co/functions/v1/lenou-billing'
US_STATES = [('AL','Alabama'),('AK','Alaska'),('AZ','Arizona'),('AR','Arkansas'),('CA','California'),('CO','Colorado'),('CT','Connecticut'),('DE','Delaware'),('DC','District of Columbia'),
             ('FL','Florida'),('GA','Georgia'),('HI','Hawaii'),('ID','Idaho'),('IL','Illinois'),('IN','Indiana'),('IA','Iowa'),('KS','Kansas'),('KY','Kentucky'),('LA','Louisiana'),('ME','Maine'),
             ('MD','Maryland'),('MA','Massachusetts'),('MI','Michigan'),('MN','Minnesota'),('MS','Mississippi'),('MO','Missouri'),('MT','Montana'),('NE','Nebraska'),('NV','Nevada'),('NH','New Hampshire'),
             ('NJ','New Jersey'),('NM','New Mexico'),('NY','New York'),('NC','North Carolina'),('ND','North Dakota'),('OH','Ohio'),('OK','Oklahoma'),('OR','Oregon'),('PA','Pennsylvania'),('RI','Rhode Island'),
             ('SC','South Carolina'),('SD','South Dakota'),('TN','Tennessee'),('TX','Texas'),('UT','Utah'),('VT','Vermont'),('VA','Virginia'),('WA','Washington'),('WV','West Virginia'),('WI','Wisconsin'),('WY','Wyoming')]
def two(en, vi):
    return f'<span class="l-en">{en}</span><span class="l-vi" lang="vi">{vi}</span>'
def wbox(name, en, vi, kind='text', auto='off', need=True, mx=100, wide=False, control=''):
    opt = '' if need else ' ' + f'<span style="font-weight: 400; color: {MUTED}">' + two('(optional)', '(không bắt buộc)') + '</span>'
    c = control or f'<input id="w-{name}" name="{name}" type="{kind}" autocomplete="{auto}" maxlength="{mx}"' + (' required' if need else '') + '>'
    return f'<div class="wf{" wide" if wide else ""}"><label for="w-{name}">{two(en, vi)}{opt}</label>{c}</div>'
wstate = '<select id="w-state" name="state" autocomplete="address-level1" required><option value=""></option>' + ''.join(f'<option value="{k}">{n}</option>' for k, n in US_STATES) + '</select>'
wstaff = '<select id="w-staff_count" name="staff_count"><option value=""></option>' + ''.join(f'<option value="{x}">{x.replace("-", "–")}</option>' for x in ('1-5', '6-10', '11-20', '21+')) + '</select>'
WAIT_CSS = f"""<style>
[hidden]{{display:none !important}}
html[data-lang=en] .l-vi,html[data-lang=vi] .l-en{{display:none !important}}
.wf{{display:flex;flex-direction:column;gap:8px;min-width:0}}.wf label{{font-size:15px;font-weight:700}}
.wf input,.wf select,.wf textarea{{width:100%;box-sizing:border-box;height:52px;padding:0 16px;border-radius:12px;border:1px solid #8A7882;background:{DEEP};color:{TEXT};font:400 17px Inter,system-ui,sans-serif}}
.wf textarea{{height:96px;padding:14px 16px;resize:vertical}}
.wf input:focus-visible,.wf select:focus-visible,.wf textarea:focus-visible{{outline:2px solid {GOLD};outline-offset:2px}}
.wf [aria-invalid=true]{{border-color:#E57373}}
.wgrid{{display:grid;grid-template-columns:1fr 1fr;gap:20px}}.wide{{grid-column:1/-1}}
.wlang{{display:flex;gap:10px}}.wlang button{{height:44px;padding:0 20px;border-radius:12px;border:1px solid {BORDER2};background:transparent;color:{TEXT};font:700 16px Inter,system-ui,sans-serif;cursor:pointer}}
.wlang button[aria-pressed=true]{{background:{GOLD};border-color:{GOLD};color:{BG}}}
.wsend{{height:56px;border:0;border-radius:14px;background:{GOLD};color:{BG};font:800 18px Inter,system-ui,sans-serif;cursor:pointer;width:100%}}.wsend[disabled]{{opacity:.6;cursor:default}}
.whide{{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}}
@media (max-width:640px){{.wgrid{{grid-template-columns:1fr}}.wcard{{padding:24px 20px !important}}}}
</style>"""
WAIT_JS = """<script>
(function () {
  var root = document.documentElement, form = document.getElementById('wform'), err = document.getElementById('werr'), send = document.getElementById('wsend');
  var q = new URLSearchParams(location.search);
  var MSG = {
    en: { salon: 'Please type your salon name.', name: 'Please type your name.', phone: 'Please type a 10-digit US phone number.', email: 'Please check the email, or leave it empty.', city: 'Please type your city.', state: 'Please pick your state.', note: 'Please make the note shorter.',
      many: 'Too many tries. Please wait an hour, or call (855) 536-6824.', net: 'We could not save it. Please try again, or call (855) 536-6824.', send: 'Join the Waiting List', busy: 'Sending…', title: 'Join the Waiting List · LeNouPOS' },
    vi: { salon: 'Bạn điền tên tiệm giúp mình.', name: 'Bạn điền tên của bạn giúp mình.', phone: 'Số phone cần đủ 10 số của Mỹ.', email: 'Bạn xem lại email, hoặc để trống.', city: 'Bạn điền thành phố giúp mình.', state: 'Bạn chọn tiểu bang giúp mình.', note: 'Lời nhắn hơi dài, bạn viết ngắn lại giúp mình.',
      many: 'Bạn gửi nhiều lần quá. Chờ một tiếng rồi thử lại, hoặc gọi (855) 536-6824.', net: 'Chưa lưu được. Bạn thử lại, hoặc gọi (855) 536-6824.', send: 'Vào danh sách chờ', busy: 'Đang gửi…', title: 'Vào danh sách chờ · LeNouPOS' }
  };
  var lang = q.has('vi') || q.get('lang') === 'vi' ? 'vi' : 'en';
  function say(t) { err.textContent = t || ''; }
  function setLang(l) {
    lang = l; root.setAttribute('data-lang', l); root.lang = l; document.title = MSG[l].title; send.textContent = MSG[l].send; say('');
    document.querySelectorAll('.wlang button').forEach(function (b) { b.setAttribute('aria-pressed', String(b.value === l)); });
  }
  document.querySelectorAll('.wlang button').forEach(function (b) { b.addEventListener('click', function () { setLang(b.value); }); });
  setLang(lang);
  function bad(field) {
    var el = document.getElementById('w-' + field);
    say(MSG[lang][field] || MSG[lang].net);
    if (el) { el.setAttribute('aria-invalid', 'true'); el.focus(); }
  }
  form.addEventListener('input', function (e) { e.target.removeAttribute('aria-invalid'); });
  form.addEventListener('submit', function (e) {
    e.preventDefault(); say('');
    var body = { action: 'waitlist', language: lang };
    new FormData(form).forEach(function (v, k) { body[k] = String(v).trim(); });
    var need = ['salon', 'name', 'phone', 'city', 'state'];
    for (var i = 0; i < need.length; i++) if (!body[need[i]]) return bad(need[i]);
    var d = body.phone.replace(/[^0-9]/g, '');
    if (d.length === 11 && d[0] === '1') d = d.slice(1);
    if (!/^[2-9][0-9]{9}$/.test(d)) return bad('phone');
    send.disabled = true; send.textContent = MSG[lang].busy;
    fetch(form.getAttribute('data-to'), { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) })
      .then(function (r) { return r.json().then(function (j) { return { s: r.status, j: j }; }); })
      .then(function (r) {
        if (r.j && r.j.ok) {
          document.getElementById('wbox').hidden = true;
          var done = document.getElementById('wdone'); done.hidden = false; done.focus({ preventScroll: true }); window.scrollTo({ top: 0, behavior: 'instant' });
        } else if (r.s === 429) say(MSG[lang].many);
        else if (r.j && r.j.error === 'check') bad(r.j.field);
        else say(MSG[lang].net);
      })
      .catch(function () { say(MSG[lang].net); })
      .then(function () { send.disabled = false; send.textContent = MSG[lang].send; });
  });
})();
</script>"""
wform = (f'<form id="wform" data-to="{WAIT_FN}" novalidate><div class="wgrid">'
         + wbox('salon', 'Salon Name', 'Tên Tiệm', auto='organization', wide=True)
         + wbox('name', 'Your Name', 'Tên Của Bạn', auto='name', mx=80) + wbox('phone', 'Phone', 'Số Phone', kind='tel', auto='tel', mx=20)
         + wbox('city', 'City', 'Thành Phố', auto='address-level2', mx=60) + wbox('state', 'State', 'Tiểu Bang', control=wstate)
         + wbox('email', 'Email', 'Email', kind='email', auto='email', need=False, mx=200, wide=True)
         + wbox('staff_count', 'How Many Technicians', 'Tiệm Có Bao Nhiêu Thợ', need=False, control=wstaff) + wbox('pos_now', 'POS or Card Machine You Use Now', 'POS Hoặc Máy Cà Thẻ Đang Dùng', need=False, mx=80)
         + wbox('note', 'Anything We Should Know', 'Bạn Muốn Nhắn Gì Thêm', need=False, wide=True, control='<textarea id="w-note" name="note" maxlength="300"></textarea>')
         + '</div><div class="whide" aria-hidden="true"><label for="w-website">Website</label><input id="w-website" name="website" tabindex="-1" autocomplete="off"></div>'
         f'<p id="werr" role="alert" style="min-height: 24px; margin: 14px 0; font-size: 16px; font-weight: 600; color: #F0A0A0"></p>'
         '<button id="wsend" class="wsend" type="submit">Join the Waiting List</button>'
         f'<p style="margin: 14px 0 0; font-size: 14px; line-height: 22px; color: {MUTED}">'
         + two('By joining, you agree that LeNou may call or email you about LeNouPOS. Nothing to pay now. See our <a href="privacy.html">Privacy Policy</a>.',
               'Khi vào danh sách, bạn đồng ý cho LeNou gọi hoặc email về LeNouPOS. Chưa phải trả tiền gì. Xem <a href="privacy.html">Privacy Policy</a>.') + '</p></form>')
wsteps = [('We call in the order salons join.', 'LeNou gọi theo thứ tự tiệm đăng ký.'),
          ('We show you LeNouPOS and answer your questions.', 'Mình cho bạn xem LeNouPOS và trả lời câu hỏi.'),
          ('If you like it, we set it up with you. First month free.', 'Bạn thích thì mình cài cùng bạn. Tháng đầu miễn phí.')]
waitpage = (WAIT_CSS + f'<section style="padding: 48px 0 80px">'
    + wrap('<div id="wbox" style="max-width: 760px; margin: 0 auto; display: flex; flex-direction: column; gap: 24px">'
           '<div class="wlang" role="group" aria-label="Language"><button type="button" value="en" aria-pressed="true">English</button><button type="button" value="vi" lang="vi" aria-pressed="false">Tiếng Việt</button></div>'
           f'<div style="display: flex; flex-direction: column; gap: 12px"><h1 style="margin: 0; font-size: 46px; line-height: 54px; font-weight: 800">{two("Join the Waiting List", "Vào danh sách chờ")}</h1>'
           f'<p style="margin: 0; font-size: 18px; line-height: 28px; color: {MUTED}">' + two('Free to join. We set up a few salons at a time, so each one gets real help.', 'Đăng ký miễn phí. LeNou giúp mỗi lần vài tiệm, để làm kỹ cho từng tiệm.') + '</p></div>'
           f'<div class="wcard" style="background: {PANEL}; border: 1px solid {BORDER}; border-radius: 24px; padding: 32px">{wform}</div>'
           '<ol style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 12px">'
           + ''.join(f'<li style="display: flex; gap: 14px; align-items: center"><span style="flex: none; width: 34px; height: 34px; border-radius: 17px; background: {GOLD}; color: {BG}; font-weight: 800; display: flex; align-items: center; justify-content: center">{n}</span><span style="font-size: 16px; line-height: 24px">{two(a, b)}</span></li>' for n, (a, b) in enumerate(wsteps, 1))
           + '</ol></div>'
           f'<div id="wdone" hidden tabindex="-1" style="max-width: 760px; margin: 0 auto; background: {PANEL}; border: 1px solid {BORDER}; border-radius: 24px; padding: 40px 32px; outline: none">'
           f'<h1 style="margin: 0 0 12px; font-size: 40px; line-height: 48px; font-weight: 800">{two("You are on the list", "Bạn đã vào danh sách")}</h1>'
           f'<p style="margin: 0 0 24px; font-size: 18px; line-height: 28px; color: {MUTED}">' + two('Thank you! We will call you when it is your turn. Questions before then? Call (855) 536-6824 or email contact@lenouai.com.', 'Cảm ơn bạn! Tới lượt, LeNou sẽ gọi bạn. Muốn hỏi trước thì gọi (855) 536-6824 hoặc email contact@lenouai.com.') + '</p>'
           + btn(two('See Features', 'Xem tính năng'), 'index.html#features', big=True) + '</div>')
    + '</section>' + WAIT_JS)
files['waitlist.html'] = page('Join the Waiting List · LeNouPOS', nav('') + waitpage + footer(), 1600, 'Join the LeNouPOS waiting list: free, nothing to pay now. Danh sách chờ LeNouPOS cho chủ tiệm nail, spa và hair salon.').replace('<html lang="en">', '<html lang="en" data-lang="en">')

for f, src in files.items():
    open(f'{root}/{f}', 'w').write(src)
open(f'{root}/CNAME', 'w').write('pos.lenouai.com\n')
open(f'{root}/404.html', 'w').write(page('Page Not Found · LeNouPOS', nav('') + '<section style="padding: 96px 0">' + wrap(f'<h1 style="margin: 0 0 16px; font-size: 44px; font-weight: 800">Page not found</h1><p style="font-size: 18px; color: {MUTED}">The page you are looking for is not here. <a href="/index.html">Go to the home page</a>.</p>') + '</section>' + footer(), 0))
print('ok', list(files))
