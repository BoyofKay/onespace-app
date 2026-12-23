"""Small, localized, browser-only exercises for individual product pages."""
from html import escape

# Matching exercise and option order across locales.
COPY = {
    'en': (
        'Pack for Lisbon', ('Passport', 'Travel adapter', 'Walking shoes'), 'Ready to go!',
        'Which laptop would you pick?', ('Air · $480', 'Pro · $520'), ('Delivered in 3 weeks', 'Delivered tomorrow'),
        ('Save $40 with Air if you can wait.', 'Pro arrives tomorrow for $40 more.'),
        'Rate your movie night', 'Your rating', 'Your partner’s rating', 'Choose a photo to read its story',
    ),
    'ar': (
        'جهّز حقيبتك لرحلة لشبونة', ('جواز السفر', 'محوّل كهربائي', 'حذاء للمشي'), 'كل شيء جاهز!',
        'أي حاسوب محمول تفضّل؟', ('إير · ٤٨٠ دولارًا', 'برو · ٥٢٠ دولارًا'), ('التوصيل خلال ٣ أسابيع', 'التوصيل غدًا'),
        ('وفّر ٤٠ دولارًا باختيار جهاز إير إذا كان بإمكانك الانتظار.', 'يصلك جهاز برو غدًا مقابل ٤٠ دولارًا إضافية.'),
        'قيّم فيلم الليلة', 'تقييمك', 'تقييم شريكك', 'اختر صورة لقراءة قصتها',
    ),
    'es': (
        'Prepara la maleta para Lisboa', ('Pasaporte', 'Adaptador de viaje', 'Calzado cómodo'), '¡Todo listo!',
        '¿Qué portátil te conviene?', ('Air · 480 USD', 'Pro · 520 USD'), ('Entrega en 3 semanas', 'Entrega mañana'),
        ('Si puedes esperar, con Air ahorras 40 USD.', 'Pro llega mañana por 40 USD más.'),
        'Puntúa la película de esta noche', 'Tu puntuación', 'La de tu pareja', 'Elige una foto para leer su historia',
    ),
    'fr': (
        'Préparez votre valise pour Lisbonne', ('Passeport', 'Adaptateur', 'Chaussures de marche'), 'Tout est prêt !',
        'Quel ordinateur choisir ?', ('Air · 480 $', 'Pro · 520 $'), ('Livraison dans 3 semaines', 'Livraison demain'),
        ('Si vous pouvez attendre, Air vous fait économiser 40 $.', 'Pour 40 $ de plus, Pro arrive demain.'),
        'Notez le film de ce soir', 'Votre note', 'Note de votre partenaire', 'Choisissez une photo pour lire son histoire',
    ),
    'de': (
        'Pack für Lissabon', ('Reisepass', 'Reiseadapter', 'Bequeme Schuhe'), 'Alles eingepackt!',
        'Welchen Laptop wählst du?', ('Air · 480 $', 'Pro · 520 $'), ('Lieferung in 3 Wochen', 'Lieferung morgen'),
        ('Wenn du warten kannst, sparst du mit Air 40 $.', 'Für 40 $ mehr kommt Pro schon morgen.'),
        'Bewerte den Film von heute Abend', 'Deine Bewertung', 'Bewertung deines Gegenübers', 'Wähle ein Foto und lies die Geschichte dazu',
    ),
}


def demo(slug, lang, ui, labels):
    pack, kit, ready, laptop, models, times, choice, film, mine, theirs, photos = COPY[lang]
    e = escape

    def icon(name):
        return f'<img src="/assets/space/{name}.webp" width="40" height="40" alt="" loading="lazy">'

    def panel(title, content, attrs=''):
        return (f'<div class="fd-demo" data-example="{slug}" lang="{lang}" {attrs}>'
                f'<h2 id="fd-prompt">{e(title)}</h2>{content}'
                f'<div class="fd-base"><small>{e(labels["demo"])}</small>'
                f'<button type="button" class="fd-reset" hidden>{e(labels["reset"])}</button></div></div>')

    if slug in ('trips', 'occasions', 'everyday'):
        budget = slug == 'occasions'
        names, icons, values, prompt, finish = {
            'everyday': (ui['soloTasks'] + [ui['flowers']], ['photo', 'reminders', 'flower'],
                         [1, 1, 1], ui['today'], ui['caughtUp']),
            'trips': (kit, ['documents', 'trips', 'places'], [1, 1, 1], pack, ready),
            'occasions': (ui['duoGifts'], ['scrapbook', 'jazz', 'dinner'],
                          [35, 65, 45], ui['soloBudget'][0], ''),
        }[slug]
        content = f'<p>{e(ui["tapGift"])}</p>' if budget else ''
        for title, image, value in zip(names, icons, values):
            price = f'<bdi>${value}</bdi>' if budget else ''
            content += (f'<label class="fd-row">{icon(image)}<span>{e(title)}</span>{price}'
                        f'<input type="checkbox" autocomplete="off" value="{value}"></label>')
        content += ('<div class="fd-meter" hidden><progress value="0" aria-labelledby="fd-prompt"></progress>'
                    '<div class="fd-status" role="status"></div></div>')
        captions = {key: ui[key] for key in ('spent', 'left', 'over')}
        captions['finish'] = finish
        return panel(prompt, content, ' '.join(f'data-{k}="{e(v)}"' for k, v in captions.items()))

    if slug == 'smart-sharing':
        content = (f'<p>{e(ui["placeCopy"])}</p><strong>{e(ui["alfama"])}</strong>'
                   '<ol class="fd-path" aria-live="polite">' + ''.join(
                       f'<li>{icon(k)}<span>{e(text)}</span></li>'
                       for k, text in zip(('places', 'tab-library', 'itinerary'), ui['sub'])) + '</ol>')
        for action in ui['action'][:2]:
            content += f'<button type="button" class="fd-action" hidden>{e(action)}</button>'
        content += f'<div class="fd-status" role="status" data-finish="{e(ui["local"])}"></div>'
        return panel(ui['placeTitle'].replace('<br>', ' '), content)

    if slug == 'watchlists':
        content = (f'<div class="fd-film">{icon("filmnight")}<strong dir="ltr">Chasing Shadows</strong></div>'
                   f'<p>{e(mine)}</p><div class="fd-stars" role="group" aria-label="{e(mine)}" dir="ltr">')
        content += ''.join(f'<button type="button" aria-label="{i} / 5" aria-pressed="false">★</button>'
                           for i in range(1, 6))
        return panel(film, content + f'</div><div class="fd-status" role="status" data-own="{e(mine)}" '
                     f'data-other="{e(theirs)}">{e(theirs)} · <bdi>4 / 5</bdi></div>')

    def picker(prompt, options, kind):
        content = f'<div class="fd-options fd-{kind}" role="group" aria-labelledby="fd-prompt">'
        for i, (html, tip) in enumerate(options):
            content += (f'<button type="button" data-tip="{e(tip)}" '
                        f'aria-pressed="{str(i == 0).lower()}">{html}</button>')
        content += f'</div><div class="fd-status" role="status">{e(options[0][1])}</div>'
        return panel(prompt, content)

    if slug == 'decide-together':
        return picker(laptop, [(f'{icon(art)}<strong>{e(model)}</strong><span>{e(time)}</span>', verdict)
                             for art, model, time, verdict in zip(('budget', 'time'), models, times, choice)], 'models')

    if slug == 'memories':
        return picker(photos, [(f'<img alt="" loading="lazy" src="/assets/why/{image}.webp"><span>{e(title)}</span>', tip)
                               for image, (title, tip) in zip(('coast', 'coffee', 'winter'), ui['duoMemories'])], 'photos')

    if slug == 'connect-care':
        return picker(ui['feel'], [(f'{icon(face)}<span>{e(title)}</span>', tip)
                                   for face, title, tip in zip(('very-low', 'low', 'okay', 'good', 'great'),
                                                               ui['moods'], ui['prompts'])], 'moods')

    raise ValueError(slug)
