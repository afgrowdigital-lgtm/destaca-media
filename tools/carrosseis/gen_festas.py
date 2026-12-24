import os, sys, html
OUT = sys.argv[1]
OR, BK, CR, PN, S1, S2 = "#FF7A1F", "#050F16", "#FFF4EA", "#10232F", "#C3CBD0", "#3A4750"
AR = "font-family:Archivo,sans-serif"
LOGO = '<svg viewBox="0 0 844 845" width="{s}" height="{s}" aria-hidden="true"><rect width="844" height="845" fill="#FF7A1F"/><circle cx="355" cy="517" r="146" fill="none" stroke="#050F16" stroke-width="93"/><rect x="455" y="147" width="92" height="516" fill="#050F16"/><rect x="620" y="570" width="92" height="92" fill="#050F16"/></svg>'
LOGO_BK = '<svg viewBox="0 0 844 845" width="{s}" height="{s}" aria-hidden="true"><rect width="844" height="845" fill="#050F16"/><circle cx="355" cy="517" r="146" fill="none" stroke="#FF7A1F" stroke-width="93"/><rect x="455" y="147" width="92" height="516" fill="#FF7A1F"/><rect x="620" y="570" width="92" height="92" fill="#FF7A1F"/></svg>'
ARROW = '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
ICONS = ['<path d="M6 3h12v18l-6-4-6 4z"/>', '<path d="M22 2L11 13M22 2l-7 20-4-9-9-4z"/>', '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>']
e = lambda s: html.escape(s, quote=False)

def page(t, body): return f'<!doctype html><html lang="pt-PT"><head><meta charset="utf-8"><title>{e(t)}</title></head><body style="margin:0">{body}</body></html>'
def frame(bg, fg, inner, extra=""):
    return f'<div style="width:1080px;height:1350px;box-sizing:border-box;padding:80px;background:{bg};color:{fg};font-family:Inter,sans-serif;position:relative;overflow:hidden;display:flex;flex-direction:column;justify-content:space-between">{extra}{inner}</div>'
def header(n, tot, bg, fg, num=True):
    logo = LOGO_BK if bg == OR else LOGO
    nc = OR if bg == BK else fg
    return f'<div style="display:flex;justify-content:space-between;align-items:center;position:relative"><div style="display:flex;align-items:center;gap:14px">{logo.format(s=60)}<span style="{AR};font-weight:800;font-size:32px;letter-spacing:-0.02em">destaca</span></div><span style="{AR};font-weight:700;font-size:28px;color:{nc}">{f"{n:02d}/{tot:02d}" if num else ""}</span></div>'
def footer(bg, fg, left="Boas festas da Destaca"):
    ac = OR if bg == BK else fg
    mut = "#8E9AA1" if bg == BK else ("#5B6770" if bg == CR else BK)
    return f'<div style="display:flex;justify-content:space-between;align-items:center;position:relative;{AR};font-weight:700;font-size:26px"><span style="color:{mut}">{left}</span><span style="display:inline-flex;align-items:center;gap:10px;color:{ac}">Desliza {ARROW.format(c=ac)}</span></div>'
def confetti(spots):
    return "".join(f'<div aria-hidden="true" style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;background:{c};transform:rotate({r}deg)"></div>' for x, y, s, c, r in spots)

def rows_cta():
    return "".join(f'<div style="display:flex;align-items:center;gap:24px;background:{BK};color:{CR};padding:26px 32px"><svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{OR}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex-shrink:0">{ic}</svg><span style="font-size:34px;font-weight:600">{t}</span></div>'
                   for ic, t in zip(ICONS, ["Guarda para voltares a ver", "Envia a um amigo empresário", "Manda “SITE” por mensagem"]))

def slide_msg(n, tot, bg, fg, sub, kicker, title, body, extra_inner="", foot="Boas festas da Destaca"):
    k = f'<span style="{AR};font-weight:800;font-size:28px;letter-spacing:0.12em;text-transform:uppercase;color:{OR if bg==BK else (fg if bg==OR else "#5B6770")}">{e(kicker)}</span>' if kicker else ""
    mid = f'<div style="display:flex;flex-direction:column;gap:40px;position:relative">{k}<h2 style="margin:0;{AR};font-weight:900;font-size:96px;line-height:0.98;letter-spacing:-0.04em;max-width:900px">{title}</h2><p style="margin:0;font-size:40px;line-height:1.4;color:{sub};max-width:860px">{e(body)}</p>{extra_inner}</div>'
    return frame(bg, fg, header(n, tot, bg, fg) + mid + footer(bg, fg, foot))

# ---------------- NATAL ----------------
def ornament(x, top, ring=380, border=64, color=OR, cap=OR):
    cx = x
    return (f'<div aria-hidden="true" style="position:absolute;left:{cx-2}px;top:0;width:4px;height:{top}px;background:{color}"></div>'
            f'<div aria-hidden="true" style="position:absolute;left:{cx-40}px;top:{top}px;width:80px;height:46px;background:{cap}"></div>'
            f'<div aria-hidden="true" style="position:absolute;left:{cx-ring//2}px;top:{top+40}px;width:{ring}px;height:{ring}px;box-sizing:border-box;border:{border}px solid {color};border-radius:50%"></div>')

def natal():
    T = 5; s = []
    extra = ornament(790, 200) + confetti([(600, 120, 22, OR, 20), (980, 330, 16, CR, 35), (560, 520, 14, CR, 10), (1000, 760, 20, OR, 45)])
    head = f'<div style="display:flex;justify-content:space-between;align-items:center;position:relative;width:560px"><div style="display:flex;align-items:center;gap:16px">{LOGO.format(s=76)}<span style="{AR};font-weight:800;font-size:36px;letter-spacing:-0.02em">destaca</span></div></div>'
    mid = f'<div style="display:flex;flex-direction:column;gap:36px;position:relative"><span style="align-self:flex-start;background:{OR};color:{BK};padding:12px 24px;{AR};font-weight:900;font-size:30px;letter-spacing:0.1em">25 DEZEMBRO</span><h1 style="margin:0;{AR};font-weight:900;font-size:176px;line-height:0.9;letter-spacing:-0.05em">Feliz<br><span style="color:{OR}">Natal.</span></h1><p style="margin:0;font-size:40px;line-height:1.35;font-weight:500;color:{S1};max-width:640px">Da Destaca para ti, para a tua família e para o teu negócio.</p></div>'
    btn = f'<div style="position:relative"><span style="display:inline-flex;align-items:center;gap:14px;background:{OR};color:{BK};padding:20px 32px;{AR};font-weight:800;font-size:30px">Desliza {ARROW.format(c=BK)}</span></div>'
    s.append(frame(BK, CR, head + mid + btn, extra))
    s.append(slide_msg(2, T, CR, BK, S2, "Obrigado", "Obrigado por nos acompanhares em 2026.",
        "Cada guardado, comentário e mensagem ajudou-nos a criar mais conteúdo útil para pequenos negócios."))
    wish = "".join(f'<div style="display:flex;align-items:center;gap:28px;padding:30px 0;border-top:2px solid #1E3442{";border-bottom:2px solid #1E3442" if i==2 else ""}"><span aria-hidden="true" style="width:30px;height:30px;background:{OR};flex-shrink:0"></span><span style="font-size:44px;font-weight:600;line-height:1.25">{t}</span></div>'
                   for i, t in enumerate(["Mesa cheia e tempo com quem gostas.", "Descanso: o negócio também merece uma pausa.", "E um janeiro cheio de clientes novos."]))
    extra3 = f'<div aria-hidden="true" style="position:absolute;width:560px;height:560px;box-sizing:border-box;border:96px solid {PN};border-radius:50%;right:-200px;top:-180px"></div>'
    s.append(frame(BK, CR, header(3, T, BK, CR) + f'<div style="display:flex;flex-direction:column;gap:44px;position:relative"><h2 style="margin:0;{AR};font-weight:900;font-size:104px;line-height:0.96;letter-spacing:-0.04em">Para ti, <span style="color:{OR}">desejamos:</span></h2><div>{wish}</div></div>' + footer(BK, CR), extra3))
    card = f'<div style="background:{CR};color:{BK};padding:34px 38px;display:flex;flex-direction:column;gap:18px;max-width:760px"><span style="{AR};font-weight:800;font-size:26px;letter-spacing:0.12em">HORÁRIO ESPECIAL</span><div style="display:flex;justify-content:space-between;font-size:36px;border-top:2px solid #E2D5C7;padding-top:16px"><span>24 dez</span><b>9h – 13h</b></div><div style="display:flex;justify-content:space-between;font-size:36px;border-top:2px solid #E2D5C7;padding-top:16px"><span>25 dez</span><b>Fechado</b></div></div>'
    s.append(slide_msg(4, T, OR, BK, BK, "Antes de fechares para as festas", "Atualiza o horário no Perfil Google.",
        "Assim nenhum cliente dá com a porta fechada.", card + '<span style="font-size:26px;font-weight:600">Exemplo ilustrativo</span>'))
    ex5 = ornament(900, 80, ring=260, border=48, color=OR, cap=OR)
    mid5 = f'<div style="display:flex;flex-direction:column;gap:38px;position:relative"><h2 style="margin:0;{AR};font-weight:900;font-size:150px;line-height:0.9;letter-spacing:-0.05em">Boas<br><span style="color:{OR}">festas!</span></h2><p style="margin:0;font-size:38px;line-height:1.35;color:{S1};max-width:860px">Envia este post a alguém com um negócio que merece um Natal tranquilo.</p><div style="display:flex;flex-direction:column;gap:14px">{rows_cta().replace(f"background:{BK}", f"background:{PN}")}</div></div>'
    foot5 = f'<div style="display:flex;justify-content:space-between;align-items:center;position:relative;{AR};font-weight:800;font-size:28px"><span>Com carinho, a equipa Destaca</span><span style="color:{OR}">@destacasite</span></div>'
    s.append(frame(BK, CR, header(5, T, BK, CR, num=False) + mid5 + foot5, ex5))
    cap = """Feliz Natal, da Destaca para ti! 🎄
Obrigado por nos acompanhares este ano — cada guardado, comentário e mensagem conta.
Antes de fechares para as festas, atualiza o horário no Perfil Google: ninguém gosta de dar com a porta fechada.
Boas festas e até já!

#feliznatal #natal2026 #pequenosnegocios #negociolocal #destacasite"""
    return "natal-2026", s, cap

# ---------------- ANO NOVO ----------------
def ano_novo():
    T = 5; s = []
    zero = f'<span aria-hidden="true" style="display:inline-block;width:206px;height:250px;box-sizing:border-box;border:54px solid {OR};border-radius:50%;margin:0 6px;vertical-align:-14px"></span>'
    big = f'<div style="{AR};font-weight:900;font-size:330px;line-height:0.85;letter-spacing:-0.05em;color:{CR};white-space:nowrap;position:relative;margin-left:-14px">2{zero}27</div>'
    extra = confetti([(120, 210, 24, OR, 15), (880, 180, 18, CR, 40), (980, 460, 26, OR, 30), (700, 1150, 18, OR, 20), (980, 1030, 14, CR, 10), (520, 260, 14, CR, 50)])
    head = f'<div style="display:flex;justify-content:space-between;align-items:center;position:relative"><div style="display:flex;align-items:center;gap:16px">{LOGO.format(s=76)}<span style="{AR};font-weight:800;font-size:36px;letter-spacing:-0.02em">destaca</span></div><span style="{AR};font-weight:700;font-size:28px;color:{OR}">01/05</span></div>'
    mid = f'<div style="display:flex;flex-direction:column;gap:40px;position:relative"><span style="align-self:flex-start;background:{OR};color:{BK};padding:12px 24px;{AR};font-weight:900;font-size:30px;letter-spacing:0.1em">31 DEZEMBRO</span>{big}<h1 style="margin:0;{AR};font-weight:900;font-size:112px;line-height:0.95;letter-spacing:-0.04em">Feliz Ano Novo.</h1><p style="margin:0;font-size:40px;line-height:1.35;font-weight:500;color:{S1};max-width:820px">Que 2027 seja o ano em que o teu negócio se destaca.</p></div>'
    btn = f'<div style="position:relative"><span style="display:inline-flex;align-items:center;gap:14px;background:{OR};color:{BK};padding:20px 32px;{AR};font-weight:800;font-size:30px">Desliza {ARROW.format(c=BK)}</span></div>'
    s.append(frame(BK, CR, head + mid + btn, extra))
    s.append(slide_msg(2, T, CR, BK, S2, "Obrigado, 2026", "Este foi o ano em que a Destaca nasceu.",
        "Obrigado por estares connosco desde o início. Cada gosto, guardado e mensagem contou.", foot="Bom ano da Destaca"))
    res = "".join(f'<div style="display:flex;align-items:center;gap:30px;padding:30px 0;border-top:2px solid #1E3442{";border-bottom:2px solid #1E3442" if i==2 else ""}"><span style="{AR};font-weight:900;font-size:64px;color:{OR};width:60px;flex-shrink:0">{i+1}</span><span style="font-size:42px;font-weight:600;line-height:1.25">{t}</span></div>'
                  for i, t in enumerate(["Aparecer quando te procuram no Google.", "Ter uma página que diz o que fazes em 5 segundos.", "Responder depressa a cada cliente."]))
    extra3 = f'<div aria-hidden="true" style="position:absolute;width:560px;height:560px;box-sizing:border-box;border:96px solid {PN};border-radius:50%;right:-200px;top:-180px"></div>'
    s.append(frame(BK, CR, header(3, T, BK, CR) + f'<div style="display:flex;flex-direction:column;gap:44px;position:relative"><h2 style="margin:0;{AR};font-weight:900;font-size:96px;line-height:0.98;letter-spacing:-0.04em">3 resoluções para o teu negócio em <span style="color:{OR}">2027</span></h2><div>{res}</div></div>' + footer(BK, CR, "Bom ano da Destaca"), extra3))
    check = "".join(f'<div style="display:flex;align-items:center;gap:22px;font-size:38px;font-weight:600"><span aria-hidden="true" style="width:46px;height:46px;background:{BK};display:flex;align-items:center;justify-content:center;flex-shrink:0"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="{OR}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12.5l5 5L20 6.5"/></svg></span>{t}</div>' for t in ["Horário atualizado", "Fotos novas", "Contacto certo"])
    s.append(slide_msg(4, T, OR, BK, BK, "Na primeira semana de janeiro", "Dá 10 minutos ao teu Perfil Google.",
        "O melhor começo de ano para quem quer ser encontrado.", f'<div style="display:flex;flex-direction:column;gap:20px">{check}</div>', foot="Bom ano da Destaca"))
    ex5 = f'<div aria-hidden="true" style="position:absolute;width:480px;height:480px;box-sizing:border-box;border:90px solid {OR};border-radius:50%;right:-200px;top:-260px"></div>' + confetti([(560, 120, 20, OR, 25), (760, 300, 14, CR, 40)])
    mid5 = f'<div style="display:flex;flex-direction:column;gap:38px;position:relative"><h2 style="margin:0;{AR};font-weight:900;font-size:150px;line-height:0.9;letter-spacing:-0.05em">Bom<br><span style="color:{OR}">ano!</span></h2><p style="margin:0;font-size:38px;line-height:1.35;color:{S1};max-width:860px">Qual é o objetivo do teu negócio para 2027? Conta-nos nos comentários.</p><div style="display:flex;flex-direction:column;gap:14px">{rows_cta().replace(f"background:{BK}", f"background:{PN}")}</div></div>'
    foot5 = f'<div style="display:flex;justify-content:space-between;align-items:center;position:relative;{AR};font-weight:800;font-size:28px"><span>Até 2027, a equipa Destaca</span><span style="color:{OR}">@destacasite</span></div>'
    s.append(frame(BK, CR, header(5, T, BK, CR, num=False) + mid5 + foot5, ex5))
    cap = """Feliz Ano Novo! 🥂
2026 foi o ano em que a Destaca nasceu — obrigado por estares connosco desde o início.
Para 2027 deixamos 3 resoluções para o teu negócio. Qual é o teu grande objetivo? Conta-nos nos comentários.
Que seja um ano para te destacares.

#felizanonovo #anonovo2027 #empreendedorismo #pequenosnegocios #destacasite"""
    return "ano-novo-2027", s, cap

for fn in (natal, ano_novo):
    slug, slides, cap = fn()
    d = os.path.join(OUT, slug); os.makedirs(d, exist_ok=True)
    for i, sl in enumerate(slides, 1):
        open(os.path.join(d, f"{i:02d}.html"), "w").write(page(f"{slug} {i:02d}", sl))
    assert cap.count("#") == 5
    open(os.path.join(d, "legenda.txt"), "w").write(cap.strip() + "\n")
    print(slug, len(slides))
