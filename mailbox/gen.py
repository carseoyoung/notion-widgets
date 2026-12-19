# envelope covers per category
cats = [
 ("ad","💰","광고","#FFE27A","#F5B800"),
 ("show","🎤","출연","#E9D5FF","#A855F7"),
 ("car","🚗","신차","#BFFBFF","#00C2C7"),
 ("event","🎟","행사","#FFD8B5","#FB8C3C"),
 ("collab","🤝","제휴","#FFD1E3","#EC4899"),
 ("bill","🧾","정산","#E8DCCF","#A0785A"),
 ("tip","💡","제보","#FFF6B3","#E3C400"),
 ("etc","📦","기타","#E5E7EB","#9CA3AF"),
]
for key,emo,name,bg,accent in cats:
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">
<defs>
 <pattern id="dots" width="28" height="28" patternUnits="userSpaceOnUse"><circle cx="4" cy="4" r="2.4" fill="{accent}" opacity=".18"/></pattern>
 <filter id="sh" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#00393A" flood-opacity=".18"/></filter>
</defs>
<rect width="1200" height="630" fill="{bg}"/>
<rect width="1200" height="630" fill="url(#dots)"/>
<g filter="url(#sh)" transform="rotate(-3 600 330)">
 <rect x="250" y="120" width="700" height="420" rx="26" fill="#FFFFFF"/>
 <path d="M250 146 Q250 120 276 120 L924 120 Q950 120 950 146 L600 380 Z" fill="#F4FEFF" stroke="#00FEFC" stroke-width="6" stroke-linejoin="round"/>
 <path d="M250 540 L520 320 M950 540 L680 320" stroke="#CFF8F9" stroke-width="5" stroke-linecap="round"/>
 <rect x="250" y="120" width="700" height="420" rx="26" fill="none" stroke="#00FEFC" stroke-width="6"/>
 <rect x="806" y="150" width="112" height="132" rx="8" fill="#fff" stroke="{accent}" stroke-width="5" stroke-dasharray="10 7"/>
 <text x="862" y="236" font-size="66" text-anchor="middle">{emo}</text>
 <circle cx="600" cy="378" r="54" fill="{accent}"/>
 <circle cx="600" cy="378" r="42" fill="none" stroke="#fff" stroke-width="4" opacity=".7"/>
 <text x="600" y="393" font-size="40" text-anchor="middle" fill="#fff" font-family="Pretendard, 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif" font-weight="800">{name}</text>
 <path d="M300 470 h220 M300 500 h150" stroke="#B5F3F5" stroke-width="10" stroke-linecap="round"/>
</g>
</svg>'''
    open(f"{key}.svg","w").write(svg)
print("ok")
