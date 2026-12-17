#!/usr/bin/env python3
"""Builds the static goldenbeach.online site (GitHub Pages).

Pages: / (links to the web app and the stores), /get/ (store by phone type), /privacy/ and
/support/ in English, /ar/privacy/ and /ar/support/ in Arabic, 404.html.
The privacy texts come from the app's own translations, so the page always says what the app
says: python3 build.py [path to compound/packages/i18n/src] (default ../compound/...).
"""
import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).parent
I18N = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / '../compound/packages/i18n/src'

APP_URL = 'https://app.goldenbeach.online:8443'
PLAY_URL = 'https://play.google.com/store/apps/details?id=online.goldenbeach.app'
APPLE_URL = 'https://apps.apple.com/eg/app/golden-beach/id6838695226'
EMAIL = 'malekelkassas444@gmail.com'
UPDATED = '2026-10-20'

SECTIONS = [
    ('collect', 'collectTitle', ['collectOwners', 'collectVisitors', 'collectGate']),
    ('not-collected', 'notCollectTitle', ['notCollectBody']),
    ('use', 'useTitle', ['useBody']),
    ('sharing', 'shareTitle', ['shareBody']),
    ('storage', 'storeTitle', ['storeBody']),
    ('retention', 'keepTitle', ['keepBody']),
    ('delete', 'deleteTitle', ['deleteBody']),
    ('children', 'childrenTitle', ['childrenBody']),
    ('changes', 'changesTitle', ['changesBody']),
    ('contact', 'contactTitle', ['contactBody']),
]

TEXT = {
    'en': {
        'tagline': 'Visitor passes for Golden Beach owners.',
        'open': 'Open Golden Beach',
        'openNote': 'Sign in on the web',
        'getApp': 'Get the app',
        'privacy': 'Privacy policy',
        'support': 'Support',
        'other': 'العربية',
        'supportTitle': 'Support',
        'supportIntro': 'Golden Beach is the visitor pass app for owners of units in the Golden Beach compound.',
        'accountTitle': 'Getting an account',
        'accountBody': 'Accounts are created by the Golden Beach management office for unit owners. '
                       'If you own a unit and have no account yet, contact the office.',
        'passwordTitle': 'Forgot your password',
        'passwordBody': 'Tap "Forgot your password?" on the sign-in screen of the app or the web, '
                        'and we email you a link to set a new one.',
        'helpTitle': 'Help with the app',
        'helpBody': 'Email us at {email} and tell us what happened, with your unit number. '
                    'We usually answer within two working days.',
        'deleteTitle': 'Deleting your account',
        'deleteBody': 'See how to delete your account and data in the privacy policy.',
        'getTitle': 'Opening the store…',
        'getBody': 'If nothing happens, choose your store:',
        'notFound': 'This page does not exist.',
        'home': 'Back to Golden Beach',
    },
    'ar': {
        'tagline': 'تصاريح الزوار لملاك Golden Beach.',
        'open': 'افتح Golden Beach',
        'openNote': 'سجّل الدخول من المتصفح',
        'getApp': 'حمّل التطبيق',
        'privacy': 'سياسة الخصوصية',
        'support': 'الدعم',
        'other': 'English',
        'supportTitle': 'الدعم',
        'supportIntro': 'Golden Beach هو تطبيق تصاريح الزوار لملاك الوحدات في كمبوند Golden Beach.',
        'accountTitle': 'الحصول على حساب',
        'accountBody': 'ينشئ مكتب إدارة Golden Beach الحسابات لملاك الوحدات. '
                       'إذا كنت تملك وحدة وليس لديك حساب بعد، تواصل مع المكتب.',
        'passwordTitle': 'نسيت كلمة المرور',
        'passwordBody': 'اضغط "نسيت كلمة المرور؟" في شاشة تسجيل الدخول في التطبيق أو المتصفح، '
                        'وسنرسل لك رابطًا لتعيين كلمة جديدة.',
        'helpTitle': 'مساعدة في التطبيق',
        'helpBody': 'راسلنا على {email} واكتب ما حدث مع رقم وحدتك. نرد عادةً خلال يومي عمل.',
        'deleteTitle': 'حذف حسابك',
        'deleteBody': 'اعرف كيف تحذف حسابك وبياناتك في سياسة الخصوصية.',
        'getTitle': 'جارٍ فتح المتجر…',
        'getBody': 'إذا لم يحدث شيء، اختر متجرك:',
        'notFound': 'هذه الصفحة غير موجودة.',
        'home': 'العودة إلى Golden Beach',
    },
}

CSS = """
:root{--bg:#EEF5F9;--card:#FFFFFF;--text:#0D2B3A;--muted:#4E6B7A;--sea:#07749A;--deep:#05506B;--sun:#F6C343;--line:#D8E6EE}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--text);font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans Arabic",Tahoma,sans-serif}
.wrap{max-width:640px;margin:0 auto;padding:16px 20px 48px}
header{display:flex;align-items:center;justify-content:space-between;min-height:56px}
.brand{display:flex;align-items:center;gap:10px;color:var(--deep);font-weight:700;font-size:19px;text-decoration:none}
.brand img{width:36px;height:36px;border-radius:9px}
.lang{color:var(--sea);text-decoration:none;font-weight:600;padding:8px 4px}
h1{font-size:30px;line-height:1.25;margin:20px 0 8px}h2{font-size:20px;color:var(--sea);margin:28px 0 6px}
p{margin:0 0 10px}.muted{color:var(--muted)}a{color:var(--sea)}
.hero{text-align:center;padding:40px 0 8px}.hero img{width:96px;height:96px;border-radius:22px;box-shadow:0 8px 24px rgba(5,80,107,.18)}
.btn{display:block;text-align:center;text-decoration:none;font-weight:700;border-radius:14px;padding:15px 18px;margin:12px 0}
.primary{background:var(--sea);color:#fff}.primary small{display:block;font-weight:500;opacity:.85}
.store{background:var(--card);color:var(--deep);border:1px solid var(--line)}
.stores{display:grid;grid-template-columns:1fr 1fr;gap:12px}.stores .btn{margin:0}
.label{font-weight:700;margin:28px 0 4px;color:var(--muted);font-size:15px}
footer{display:flex;gap:18px;justify-content:center;margin-top:36px;font-size:15px}
"""


def esc(s):
    return html.escape(s, quote=True)


def page(lang, title, body, path, other_path, extra_head=''):
    d = 'rtl' if lang == 'ar' else 'ltr'
    t = TEXT[lang]
    return f"""<!doctype html>
<html lang="{lang}" dir="{d}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="canonical" href="https://goldenbeach.online{path}">
<style>{CSS}</style>{extra_head}
</head>
<body><div class="wrap">
<header><a class="brand" href="{'/ar/' if lang == 'ar' else '/'}"><img src="/icon-512.png" alt="">Golden Beach</a>
<a class="lang" href="{other_path}" hreflang="{'en' if lang == 'ar' else 'ar'}">{t['other']}</a></header>
<main>
{body}
</main>
</div></body>
</html>
"""


def write(rel, content):
    out = ROOT / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(content, encoding='utf-8')


def prefix(lang):
    return '/ar' if lang == 'ar' else ''


def home(lang):
    t = TEXT[lang]
    p = prefix(lang)
    body = f"""<div class="hero"><img src="/icon-512.png" alt="Golden Beach"><h1>Golden Beach</h1>
<p class="muted">{esc(t['tagline'])}</p></div>
<a class="btn primary" href="{APP_URL}/login">{esc(t['open'])}<small>{esc(t['openNote'])}</small></a>
<p class="label">{esc(t['getApp'])}</p>
<div class="stores"><a class="btn store" href="{APPLE_URL}">App Store</a><a class="btn store" href="{PLAY_URL}">Google Play</a></div>
<footer><a href="{p}/privacy/">{esc(t['privacy'])}</a><a href="{p}/support/">{esc(t['support'])}</a></footer>"""
    other = '/' if lang == 'ar' else '/ar/'
    write(f"{p.strip('/')}/index.html" if p else 'index.html',
          page(lang, 'Golden Beach', body, f'{p}/', other))


def privacy(lang, strings):
    t = TEXT[lang]
    s = strings['privacy']
    p = prefix(lang)
    parts = [f"<h1>{esc(s['title'])}</h1>",
             f"<p class=\"muted\">{esc(s['updated'].replace('{{date}}', UPDATED))}</p>",
             f"<p>{esc(s['intro'])}</p>"]
    for sid, title, keys in SECTIONS:
        parts.append(f'<section id="{sid}"><h2>{esc(s[title])}</h2>')
        for k in keys:
            text = esc(s[k]).replace('{{email}}', f'<a href="mailto:{EMAIL}">{EMAIL}</a>')
            parts.append(f'<p>{text}</p>')
        parts.append('</section>')
    parts.append(f'<footer><a href="{p}/">Golden Beach</a><a href="{p}/support/">{esc(t["support"])}</a></footer>')
    other = '/privacy/' if lang == 'ar' else '/ar/privacy/'
    write(f"{p.strip('/') + '/' if p else ''}privacy/index.html",
          page(lang, f"{s['title']} · Golden Beach", '\n'.join(parts), f'{p}/privacy/', other))


def support(lang):
    t = TEXT[lang]
    p = prefix(lang)
    mail = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
    body = f"""<h1>{esc(t['supportTitle'])}</h1><p>{esc(t['supportIntro'])}</p>
<h2>{esc(t['accountTitle'])}</h2><p>{esc(t['accountBody'])}</p>
<h2>{esc(t['passwordTitle'])}</h2><p>{esc(t['passwordBody'])}</p>
<h2>{esc(t['helpTitle'])}</h2><p>{esc(t['helpBody']).replace('{email}', mail)}</p>
<h2>{esc(t['deleteTitle'])}</h2><p><a href="{p}/privacy/#delete">{esc(t['deleteBody'])}</a></p>
<a class="btn primary" href="{APP_URL}/login">{esc(t['open'])}</a>
<div class="stores"><a class="btn store" href="{APPLE_URL}">App Store</a><a class="btn store" href="{PLAY_URL}">Google Play</a></div>
<footer><a href="{p}/">Golden Beach</a><a href="{p}/privacy/">{esc(t['privacy'])}</a></footer>"""
    other = '/support/' if lang == 'ar' else '/ar/support/'
    write(f"{p.strip('/') + '/' if p else ''}support/index.html",
          page(lang, f"{t['supportTitle']} · Golden Beach", body, f'{p}/support/', other))


def get_page():
    t = TEXT['en']
    redirect = f"""
<script>
(function(){{var u=navigator.userAgent||'';
if(/iphone|ipad|ipod/i.test(u)||(/macintosh/i.test(u)&&'ontouchend' in document))location.replace({json.dumps(APPLE_URL)});
else if(/android/i.test(u))location.replace({json.dumps(PLAY_URL)});
else location.replace('/');}})();
</script>"""
    body = f"""<h1>{esc(t['getTitle'])}</h1><p class="muted">{esc(t['getBody'])}</p>
<div class="stores"><a class="btn store" href="{APPLE_URL}">App Store</a><a class="btn store" href="{PLAY_URL}">Google Play</a></div>"""
    write('get/index.html', page('en', 'Golden Beach app', body, '/get/', '/ar/', redirect))


def not_found():
    body = f"""<h1>404</h1><p>{esc(TEXT['en']['notFound'])}</p><p dir="rtl">{esc(TEXT['ar']['notFound'])}</p>
<a class="btn primary" href="/">{esc(TEXT['en']['home'])}</a>"""
    write('404.html', page('en', 'Not found · Golden Beach', body, '/404.html', '/ar/'))


def main():
    for lang in ('en', 'ar'):
        strings = json.loads((I18N / f'{lang}.json').read_text(encoding='utf-8'))
        home(lang)
        privacy(lang, strings)
        support(lang)
    get_page()
    not_found()
    write('CNAME', 'goldenbeach.online\n')
    write('.nojekyll', '')
    print('built')


if __name__ == '__main__':
    main()
