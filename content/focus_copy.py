"""Localized feature pages. The bar separates the two parts of the headline."""

LOCALES = ('en', 'ar', 'es', 'fr', 'de')

PAGES = {
    'everyday': (
        ('Your week,|at a glance.',
         'See your next appointment and the errands still on your list. Share the grocery list with your partner so you can both check things off.'),
        ('أسبوعك|في لمحة.',
         'راجع موعدك القادم وما تبقّى من مهامك. شارك قائمة المشتريات مع شريكك ليضع كل منكما علامة على ما اشتراه.'),
        ('Tu semana,|de un vistazo.',
         'Consulta tu próxima cita y los recados que te quedan. Comparte la lista de la compra con tu pareja para que cada uno marque lo que ya ha comprado.'),
        ('Votre semaine|en un coup d’œil.',
         'Retrouvez votre prochain rendez-vous et les courses à faire. Partagez la liste avec votre partenaire pour que chacun puisse cocher ses achats.'),
        ('Deine Woche|auf einen Blick.',
         'Sieh nach, wann dein nächster Termin ist und was du noch erledigen musst. Teilt euch eine Einkaufsliste, auf der ihr beide abhaken könnt, was schon im Korb liegt.'),
    ),
    'decide-together': (
        ('Compare options.|Plan your next step.',
         'Which laptop fits your needs? Compare prices and specs, invite your partner to weigh in and keep the decision with your next steps.'),
        ('قارن الخيارات|وحدّد خطوتك التالية.',
         'أي حاسوب محمول يناسبك؟ قارن الأسعار والمواصفات، واطلب رأي شريكك، وسجّل قرارك مع الخطوات التالية.'),
        ('Compara opciones|y decide qué hacer.',
         '¿Qué portátil te conviene más? Compara precios y características, pide la opinión de tu pareja y anota tu decisión junto con los próximos pasos.'),
        ('Comparez les options|pour faire votre choix.',
         'Quel ordinateur portable vous convient le mieux ? Comparez les prix et les caractéristiques, demandez l’avis de votre partenaire et notez votre choix avec les prochaines étapes.'),
        ('Optionen vergleichen,|dann entscheiden.',
         'Welcher Laptop passt zu dir? Vergleiche Preise und Ausstattung, hol dir eine zweite Meinung ein und halte fest, wie du dich entschieden hast und was als Nächstes ansteht.'),
    ),
    'trips': (
        ('Your whole trip,|in one place.',
         'Compare flights, plan each day and keep your booking confirmations handy. Traveling together? You can both add stops to the itinerary.'),
        ('رحلتك كاملة|في مكان واحد.',
         'قارن الرحلات الجوية، وخطّط لكل يوم واحتفظ بتأكيدات الحجز في متناول يدك. وإذا سافرتما معًا، يمكن لكل منكما إضافة محطات إلى برنامج الرحلة.'),
        ('Todo tu viaje|en un solo lugar.',
         'Compara vuelos, organiza cada día y ten a mano las confirmaciones de reserva. Si viajáis en pareja, los dos podéis añadir paradas al itinerario.'),
        ('Tout votre voyage|au même endroit.',
         'Comparez les vols, préparez chaque journée et gardez vos confirmations de réservation à portée de main. À deux, chacun peut ajouter des étapes à l’itinéraire.'),
        ('Deine ganze Reise|an einem Ort.',
         'Vergleiche Flüge, plane jeden Tag und halte deine Buchungsbestätigungen griffbereit. Wenn ihr zu zweit reist, könnt ihr beide die Route ergänzen.'),
    ),
    'occasions': (
        ('Find a gift|that fits your budget.',
         'Save gift ideas, record what you spend and see what’s left for the cake. Keep the surprise private or plan the celebration together.'),
        ('اختر هدية|تناسب ميزانيتك.',
         'اجمع أفكار الهدايا وسجّل نفقاتك لتعرف كم تبقّى للكعكة. احتفظ بالمفاجأة لنفسك أو خطّط للاحتفال مع شريكك.'),
        ('Elige un regalo|que encaje en tu presupuesto.',
         'Guarda ideas de regalo, anota los gastos y mira cuánto te queda para la tarta. Mantén la sorpresa en secreto u organiza la fiesta en pareja.'),
        ('Un cadeau qui respecte|votre budget.',
         'Gardez vos idées de cadeaux, notez vos dépenses et voyez combien il reste pour le gâteau. Gardez la surprise pour vous ou organisez la fête à deux.'),
        ('Ein Geschenk, das|ins Budget passt.',
         'Sammle Geschenkideen, trage Ausgaben ein und sieh nach, was für die Torte übrig bleibt. Behalte die Überraschung für dich oder plant die Feier gemeinsam.'),
    ),
    'connect-care': (
        ('A journal for you.|Letters for two.',
         'Write down how you feel while the day is still fresh. Send your partner a little encouragement now or a letter to open on a special date.'),
        ('يوميات لك|ورسائل تجمعكما.',
         'دوّن مشاعرك وتفاصيل يومك قبل أن تنساها. أرسل لشريكك كلمة تشجيع الآن أو رسالة يفتحها في يوم مميّز.'),
        ('Un diario para ti.|Cartas para dos.',
         'Anota cómo te sientes mientras aún recuerdas los detalles del día. Envía unas palabras de ánimo a tu pareja o escríbele una carta para que la abra en una fecha especial.'),
        ('Un journal pour soi.|Des lettres à deux.',
         'Notez ce que vous ressentez tant que la journée est encore fraîche dans votre esprit. Envoyez un mot d’encouragement à votre partenaire ou écrivez une lettre à ouvrir à une date spéciale.'),
        ('Ein Tagebuch für dich.|Briefe für euch.',
         'Schreib auf, wie du dich fühlst, solange der Tag noch frisch in Erinnerung ist. Schick deinem Lieblingsmenschen ein paar aufmunternde Worte oder einen Brief für einen besonderen Tag.'),
    ),
    'watchlists': (
        ('One watchlist|across streaming apps.',
         'Save films and shows from different services, then see which ones you both want to watch. Keep collections for songs, books and days out, too.'),
        ('قائمة مشاهدة واحدة|لكل منصّاتك.',
         'اجمع الأفلام والمسلسلات من منصّات مختلفة، واكتشف ما ترغبان في مشاهدته معًا. وأنشئ مجموعات للأغاني والكتب وأفكار الخروج أيضًا.'),
        ('Una lista de películas|para varias plataformas.',
         'Guarda películas y series de distintas plataformas y descubre cuáles os apetece ver a los dos. También puedes crear colecciones de canciones, libros y planes para salir.'),
        ('Vos films et séries|sur une seule liste.',
         'Rassemblez les films et séries de plusieurs plateformes et repérez les titres qui vous tentent tous les deux. Créez aussi des collections de chansons, de livres et d’idées de sorties.'),
        ('Eine Merkliste|für mehrere Streamingdienste.',
         'Sammle Filme und Serien von verschiedenen Anbietern und finde heraus, worauf ihr beide Lust habt. Auch Songs, Bücher und Ausflugsideen haben eigene Sammlungen.'),
    ),
    'memories': (
        ('Keep the story|behind each photo.',
         'Save the photo of your first night in the new apartment and write down why you ate dinner on the floor. Build a scrapbook on your own or together.'),
        ('احتفظ بالحكاية|وراء كل صورة.',
         'احفظ صورة ليلتك الأولى في الشقة الجديدة واكتب حكاية العشاء على الأرض قبل وصول الأثاث. صمّم ألبومًا بمفردك أو مع شريكك.'),
        ('Guarda la historia|de cada foto.',
         'Guarda la foto de la primera noche en tu nuevo piso y cuenta por qué cenaste en el suelo. Crea un álbum a tu aire o en pareja.'),
        ('Gardez l’histoire|de chaque photo.',
         'Gardez la photo de votre première soirée dans le nouvel appartement et racontez pourquoi vous avez dîné par terre. Créez un album en solo ou à deux.'),
        ('Bewahre die Geschichte|hinter jedem Foto.',
         'Speichere das Foto vom ersten Abend in der neuen Wohnung und schreib dazu, warum du auf dem Boden gegessen hast. Gestalte dein Album allein oder zu zweit.'),
    ),
    'smart-sharing': (
        ('Save a link|where it belongs.',
         'Use your phone’s Share button to send a place, a film or a gift idea to OneSpace. Choose where to save it now or sort it later.'),
        ('احفظ كل رابط|في مكانه.',
         'استخدم زر المشاركة في هاتفك لإرسال رابط لمكان أو فيلم أو هدية إلى OneSpace. اختر مكان حفظه الآن أو رتّبه لاحقًا.'),
        ('Guarda cada enlace|en su sitio.',
         'Usa el botón Compartir del móvil para enviar un lugar, una película o una idea de regalo a OneSpace. Elige dónde guardarlo ahora o clasifícalo más tarde.'),
        ('Chaque lien|à sa place.',
         'Envoyez un lieu, un film ou une idée de cadeau à OneSpace avec le bouton de partage de votre téléphone. Choisissez où ranger le lien tout de suite ou triez vos trouvailles plus tard.'),
        ('Für jeden Link|der richtige Platz.',
         'Schick Orte, Filme oder Geschenkideen über die Teilen-Funktion deines Handys an OneSpace. Wähle gleich aus, wo du den Link speichern möchtest, oder sortiere ihn später ein.'),
    ),
}

LABELS = {
    'how': ('How it works', 'كيف تعمل الميزة؟', 'Cómo funciona', 'Comment ça marche', 'So funktioniert’s'),
    'try': ('Try it here', 'جرّبها هنا', 'Pruébalo aquí', 'Essayez ici', 'Hier ausprobieren'),
    'next': ('Next', 'التالي', 'Siguiente', 'Suivant', 'Weiter'),
    'prev': ('Back', 'السابق', 'Atrás', 'Retour', 'Zurück'),
    'tutorial': ('Step-by-step tutorial', 'شرح خطوة بخطوة', 'Tutorial paso a paso', 'Tutoriel pas à pas', 'Schritt-für-Schritt-Anleitung'),
    'open': ('Explore all features', 'اكتشف كل المزايا', 'Ver todas las funciones', 'Découvrir toutes les fonctionnalités', 'Alle Funktionen entdecken'),
    'more': ('Keep exploring', 'اكتشف المزيد', 'Sigue explorando', 'Pour aller plus loin', 'Mehr entdecken'),
    'example': ('Example', 'مثال', 'Ejemplo', 'Exemple', 'Beispiel'),
    'path': ('Where to find it', 'أين تجدها؟', 'Dónde encontrarlo', 'Où trouver cette fonction', 'Hier findest du die Funktion'),
    'demo': ('Sample data only', 'بيانات تجريبية فقط', 'Solo datos de ejemplo', 'Données fictives uniquement', 'Nur Beispieldaten'),
    'steps': ('Steps', 'الخطوات', 'Pasos', 'Étapes', 'Schritte'),
    'reset': ('Start over', 'إعادة البدء', 'Empezar de nuevo', 'Recommencer', 'Neu starten'),
    'related': ('Related guides', 'أدلة ذات صلة', 'Guías relacionadas', 'Guides associés', 'Passende Ratgeber'),
}


def copy_for(lang, slug):
    return PAGES[slug][LOCALES.index(lang)]


def labels(lang):
    i = LOCALES.index(lang)
    return {key: row[i] for key, row in LABELS.items()}
