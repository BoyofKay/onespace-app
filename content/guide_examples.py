"""Practical examples, plus the search text used by the guide directory and page metadata."""
from typing import NamedTuple


class Example(NamedTuple):
    title: str
    description: str
    heading: str
    steps: tuple[str, str, str]
    link: str


# Each article keeps its existing URL and points to the feature used in the example.
EXAMPLES = {
    'guide-one-place-for-everything': ('smart-sharing', {
        'en': Example(
            'How to organize saved links and plan your week',
            'Turn saved links and screenshots into a weekly plan. Try a ten-minute routine with a concert, a café and a recipe you want to keep.',
            'A ten-minute weekly plan for your saved links',
            ('Start with the latest three things you saved. If concert tickets go on sale on Tuesday, put the ticket link in a reminder for Tuesday morning.',
             'Save the café address under Places. A note like “near the station, open early” helps you find it on your next trip.',
             'Keep the recipe in a note. If you want to cook it this week, add only the missing ingredients to your shopping list. Leave the rest of your saved links for another day.'),
            'See how Smart Share saves links from other apps'),
        'ar': Example(
            'كيف ترتّب روابطك المحفوظة وتخطّط لأسبوعك؟',
            'حوّل الروابط ولقطات الشاشة إلى خطة أسبوعية في عشر دقائق. جرّبها مع تذاكر حفلة وعنوان مقهى ووصفة تريد الاحتفاظ بها.',
            'عشر دقائق لترتيب روابطك قبل بداية الأسبوع',
            ('ابدأ بآخر ثلاثة أشياء حفظتها. إذا بدأ بيع تذاكر الحفلة يوم الثلاثاء، أنشئ تذكيرًا لصباح الثلاثاء وأضف إليه رابط الحجز.',
             'احفظ عنوان المقهى ضمن الأماكن، واكتب بجانبه «قريب من المحطة ويفتح مبكرًا» لتتذكّر سبب اختيارك له في رحلتك المقبلة.',
             'احتفظ بالوصفة في ملاحظة. إذا قررت تحضيرها هذا الأسبوع، أضف المكوّنات الناقصة فقط إلى قائمة المشتريات. اترك بقية الروابط ليوم آخر.'),
            'تعرّف على طريقة حفظ الروابط من التطبيقات الأخرى بالمشاركة الذكية'),
        'es': Example(
            'Cómo ordenar tus enlaces y planificar la semana',
            'Convierte los enlaces y las capturas de pantalla en un plan semanal. Prueba esta rutina de diez minutos con un concierto, un café y una receta.',
            'Diez minutos para organizar la semana con tus enlaces',
            ('Empieza por las tres últimas cosas que guardaste. Si las entradas del concierto salen a la venta el martes, crea un recordatorio para esa mañana y añade el enlace de compra.',
             'Guarda la dirección de la cafetería en Lugares. Una nota como «cerca de la estación, abre temprano» te ayudará a encontrarla en tu próximo viaje.',
             'Deja la receta en una nota. Si quieres prepararla esta semana, añade a la lista de la compra solo los ingredientes que te falten. Los demás enlaces pueden esperar.'),
            'Cómo guardar enlaces desde otras aplicaciones'),
        'fr': Example(
            'Comment trier ses liens et planifier sa semaine',
            'Transformez vos liens et captures d’écran en un programme pour la semaine. Essayez cette méthode en dix minutes avec un concert, un café et une recette.',
            'Dix minutes pour organiser la semaine à partir de vos liens',
            ('Reprenez les trois derniers éléments enregistrés. Si la billetterie du concert ouvre mardi, programmez un rappel pour mardi matin avec le lien de réservation.',
             'Enregistrez l’adresse du café dans vos lieux. Une note comme « près de la gare, ouvre tôt » vous aidera à le retrouver lors de votre prochain voyage.',
             'Gardez la recette dans une note. Si vous comptez la préparer cette semaine, ajoutez les ingrédients manquants à la liste de courses. Les autres liens peuvent attendre.'),
            'Comment enregistrer des liens depuis d’autres applications'),
        'de': Example(
            'Gespeicherte Links sortieren und die Woche planen',
            'Mach aus Links und Screenshots einen Wochenplan. Probiere es in zehn Minuten mit einem Konzert, einem Café und einem Rezept aus.',
            'In zehn Minuten von der Linksammlung zum Wochenplan',
            ('Nimm dir zuerst die letzten drei gespeicherten Dinge vor. Beginnt der Kartenverkauf für das Konzert am Dienstag? Lege für Dienstagmorgen eine Erinnerung mit dem Ticketlink an.',
             'Speichere die Adresse des Cafés unter deinen Orten. Mit dem Hinweis „nahe am Bahnhof, früh geöffnet“ findest du es bei der nächsten Reise wieder.',
             'Bewahre das Rezept in einer Notiz auf. Willst du es diese Woche ausprobieren, kommen nur die fehlenden Zutaten auf die Einkaufsliste. Die übrigen Links können warten.'),
            'So speicherst du Links aus anderen Apps'),
    }),
    'guide-time-zone-routines': ('connect-care', {
        'en': Example(
            'How to plan calls across time zones as a couple',
            'Find a regular time to talk in a long-distance relationship. Try a sample call schedule across two time zones and a message for when work runs late.',
            'When can we call if we’re six hours apart?',
            ('Write down the times you can talk on Saturday. If one of you is free from 9 to 11 in the morning and the other from 4 to 6 in the afternoon, six hours ahead, you have one hour in common.',
             'Try 10:15 am for one person and 4:15 pm for the other. Put both local times in your plan and check them again when either city changes its clocks.',
             'Agree on a backup message. “Work ran late. I’d love to hear about your day. Can we talk tomorrow at the same time?” leaves room for a reply whenever it suits you.'),
            'Explore letters and daily check-ins for the days you miss each other'),
        'ar': Example(
            'كيف تنسّقان مكالماتكما مع اختلاف التوقيت؟',
            'اختارا موعدًا ثابتًا للتواصل عن بُعد. إليكما مثالًا لمكالمة بين مدينتين يفصل بينهما ست ساعات ورسالة بديلة إذا تأخر أحدكما في العمل.',
            'متى نتحدث إذا كان فرق التوقيت ست ساعات؟',
            ('اكتبا أوقات فراغكما يوم السبت. إذا تفرّغ أحدكما من التاسعة إلى الحادية عشرة صباحًا والآخر من الرابعة إلى السادسة مساءً في مدينة تسبق الأولى بست ساعات، فلديكما ساعة مشتركة.',
             'جرّبا العاشرة والربع صباحًا في المدينة الأولى والرابعة والربع مساءً في الثانية. سجّلا التوقيتين وراجعا الموعد عند تغيّر التوقيت الصيفي في أيّ من المدينتين.',
             'اتفقا على رسالة بديلة، مثل «تأخرت في العمل واشتقت إلى سماع أخبار يومك. ما رأيك أن نتحدث غدًا في الموعد نفسه؟». هكذا يستطيع الطرف الآخر الرد حين يتفرّغ.'),
            'اكتشفا الرسائل والتواصل اليومي حين تتعذّر المكالمة'),
        'es': Example(
            'Cómo organizar llamadas en pareja con diferencia horaria',
            'Buscad un momento para hablar en una relación a distancia. Probad este horario con seis horas de diferencia y un mensaje por si se alarga el trabajo.',
            '¿Cuándo llamarnos con seis horas de diferencia?',
            ('Anotad cuándo podéis hablar el sábado. Si una persona está libre de 9 a 11 y la otra de 16 a 18 en una ciudad que va seis horas por delante, tenéis una hora en común.',
             'Probad a las 10:15 en la primera ciudad y a las 16:15 en la segunda. Anotad ambas horas y comprobadlas de nuevo cuando cambie la hora en alguna de las dos ciudades.',
             'Acordad un mensaje alternativo. «Se me ha alargado el trabajo. Me apetece saber cómo te ha ido el día. ¿Hablamos mañana a la misma hora?» Así la otra persona puede responder cuando tenga un rato.'),
            'Descubrid las cartas y los mensajes diarios para cuando no podáis hablar'),
        'fr': Example(
            'Quand s’appeler en couple malgré le décalage horaire ?',
            'Trouvez un créneau régulier pour vous parler à distance. Voici un exemple avec six heures de décalage et un message à envoyer en cas d’imprévu.',
            'Quand s’appeler avec six heures de décalage ?',
            ('Notez vos disponibilités du samedi. Si l’un de vous est libre de 9 h à 11 h et l’autre de 16 h à 18 h dans une ville qui a six heures d’avance, vous avez une heure en commun.',
             'Essayez 10 h 15 dans la première ville, soit 16 h 15 dans la seconde. Notez les deux heures locales et vérifiez-les à chaque changement d’heure.',
             'Prévoyez un message en cas d’imprévu. « J’ai fini tard au travail. J’aimerais bien que tu me racontes ta journée. On s’appelle demain à la même heure ? » L’autre pourra répondre à son rythme.'),
            'Découvrez les lettres et les petits mots du quotidien entre deux appels'),
        'de': Example(
            'Fernbeziehung mit Zeitverschiebung – wann telefonieren?',
            'Findet einen festen Termin für eure Anrufe. Ein Beispiel mit sechs Stunden Zeitunterschied und einer Nachricht für lange Arbeitstage.',
            'Wann telefonieren wir bei sechs Stunden Zeitunterschied?',
            ('Schreibt auf, wann ihr am Samstag Zeit habt. Hat eine Person von 9 bis 11 Uhr Zeit und die andere von 16 bis 18 Uhr in einer Stadt, die sechs Stunden voraus ist, bleibt eine gemeinsame Stunde.',
             'Probiert es um 10:15 Uhr am ersten Ort und 16:15 Uhr am zweiten. Haltet beide Ortszeiten fest und prüft sie bei jeder Zeitumstellung.',
             'Vereinbart eine kurze Nachricht, falls etwas dazwischenkommt. „Ich musste länger arbeiten. Ich würde gern hören, wie dein Tag war. Telefonieren wir morgen zur gleichen Zeit?“ So kann die andere Person in Ruhe antworten.'),
            'Entdeckt Briefe und tägliche Check-ins für die Zeit zwischen euren Anrufen'),
    }),
    'guide-recurring-home-checklists': ('everyday', {
        'en': Example(
            'How to split household chores with a weekly checklist',
            'Share the weekly chores, including the work of remembering them. Try a grocery and laundry checklist for two that also works when shifts change.',
            'How do we split chores when our shifts change?',
            ('Before the week starts, each of you picks one job to handle from start to finish. This week one person takes groceries and the other takes laundry.',
             'For groceries, check the fridge on Thursday, write a list and shop on Friday. For laundry, wash the uniforms on Friday and have them dry and ready by Sunday.',
             'If Friday turns into a late shift, agree on a specific swap. “Can you shop on Friday? I’ll take the uniforms this weekend.” Change the list straight away so neither of you needs to chase the other.'),
            'See how to share a to-do list and set reminders'),
        'ar': Example(
            'كيف تتقاسمان مهام البيت بقائمة أسبوعية؟',
            'تقاسما مسؤولية مهام البيت من التخطيط حتى التنفيذ. جرّبا قائمة أسبوعية للمشتريات والغسيل يمكن تعديلها مع تغيّر مناوبات العمل.',
            'كيف نوزّع مهام البيت مع تغيّر مناوبات العمل؟',
            ('قبل بداية الأسبوع، اختارا مهمتين يتولّى كل منكما إحداهما من البداية إلى النهاية. هذا الأسبوع يتولّى أحدكما المشتريات والآخر الغسيل.',
             'تشمل المشتريات تفقّد الثلاجة يوم الخميس وإعداد القائمة والتسوّق يوم الجمعة. ويشمل الغسيل غسل ملابس العمل يوم الجمعة والتأكد من أنها جافة وجاهزة بحلول الأحد.',
             'إذا امتدّ العمل مساء الجمعة، اتفقا على تبادل واضح للمهام. «هل يمكنك شراء احتياجاتنا يوم الجمعة؟ سأتولّى غسيل ملابس العمل هذا الأسبوع». عدّلا القائمة فورًا حتى لا يضطر أحدكما إلى تذكير الآخر.'),
            'تعرّفا على قوائم المهام المشتركة والتذكيرات'),
        'es': Example(
            'Cómo repartir las tareas de casa con una lista semanal',
            'Repartid las tareas de casa y el trabajo de recordarlas. Probad una lista semanal de compra y colada para dos que se adapta a los cambios de turno.',
            '¿Cómo repartir las tareas si cambian los turnos?',
            ('Antes de empezar la semana, elegid una tarea por persona y asumidla de principio a fin. Esta semana una persona se encarga de la compra y la otra de la colada.',
             'Para la compra, toca revisar la nevera el jueves, hacer la lista y comprar el viernes. Para la colada, hay que lavar los uniformes el viernes y dejarlos secos y listos para el domingo.',
             'Si el viernes toca trabajar hasta tarde, proponed un intercambio concreto. «¿Puedes hacer la compra el viernes? Yo me ocupo de los uniformes este fin de semana». Actualizad la lista en ese momento para evitar recordatorios entre vosotros.'),
            'Cómo compartir una lista de tareas y crear recordatorios'),
        'fr': Example(
            'Comment répartir les tâches ménagères à deux',
            'Partagez les tâches ménagères et la charge d’y penser. Essayez une liste de courses et de lessive qui s’adapte à vos horaires de travail.',
            'Comment se répartir les tâches quand les horaires changent ?',
            ('Avant le début de la semaine, choisissez chacun une tâche à prendre en charge de bout en bout. Cette semaine, l’un s’occupe des courses, l’autre du linge.',
             'Pour les courses, vérifiez le frigo jeudi, préparez la liste et faites les achats vendredi. Pour le linge, lavez les tenues de travail vendredi pour qu’elles soient sèches et prêtes dimanche.',
             'Si vous finissez tard vendredi, proposez un échange précis. « Tu peux faire les courses vendredi ? Je m’occupe des tenues ce week-end. » Mettez la liste à jour aussitôt pour éviter d’avoir à vous relancer.'),
            'Comment partager une liste de tâches et créer des rappels'),
        'de': Example(
            'Hausarbeit zu zweit mit einem Wochenplan aufteilen',
            'Teilt die Hausarbeit und das Drandenken. Probiert eine Wochenliste für Einkauf und Wäsche aus, die sich an wechselnde Schichten anpassen lässt.',
            'Wie teilen wir die Hausarbeit bei wechselnden Schichten auf?',
            ('Übernehmt vor Wochenbeginn jeweils eine Aufgabe von Anfang bis Ende. Diese Woche kümmert sich eine Person um den Einkauf und die andere um die Wäsche.',
             'Zum Einkauf gehört, am Donnerstag den Kühlschrank zu prüfen, eine Liste zu schreiben und am Freitag einzukaufen. Die Arbeitskleidung kommt am Freitag in die Wäsche und soll am Sonntag trocken und einsatzbereit sein.',
             'Bei einer Spätschicht am Freitag hilft ein konkreter Tausch. „Kannst du am Freitag einkaufen? Ich kümmere mich am Wochenende um die Arbeitskleidung.“ Ändert gleich die Liste, damit niemand nachfragen muss.'),
            'So teilt ihr Aufgabenlisten und richtet Erinnerungen ein'),
    }),
    'guide-reunion-trip-checklist': ('trips', {
        'en': Example(
            'Long-distance relationship visit checklist',
            'Planning a visit to your partner? Compare the full cost of two flights and use this arrival checklist for airport pickup, delays and the first night.',
            'Which flight is cheaper once we include the ride home?',
            ('Before booking, compare two fares for the same day. A $140 flight landing after the last train needs a $45 taxi. A $160 flight arriving earlier leaves time for an $8 train. The earlier trip saves $17.',
             'The day before, put the flight number, local arrival time and terminal in the trip. Pick one meeting spot, such as the café beside the arrivals exit, and agree who will check for delays.',
             'Before boarding, save the address and a backup route in case you miss the train. Decide who will bring dinner so the first evening together is yours.'),
            'Explore flight comparisons, bookings and packing lists'),
        'ar': Example(
            'قائمة تجهيزات السفر للقاء شريك حياتك',
            'هل تخططان للقاء بعد فترة من البُعد؟ قارنا تكلفة رحلتين مع المواصلات وجهّزا خطة للاستقبال في المطار وتأخّر الطائرة والليلة الأولى.',
            'أي الرحلتين أوفر بعد حساب المواصلات من المطار؟',
            ('قبل الحجز، قارنا رحلتين في اليوم نفسه. تذكرة بقيمة ١٤٠ دولارًا تعني الوصول بعد آخر قطار ودفع ٤٥ دولارًا لسيارة أجرة. أما الرحلة الأبكر فتكلف ١٦٠ دولارًا ويتبقى وقت لقطار بقيمة ٨ دولارات. توفّران هكذا ١٧ دولارًا.',
             'قبل السفر بيوم، أضيفا رقم الرحلة وموعد الوصول بالتوقيت المحلي ومبنى الوصول إلى الخطة. اختارا مكانًا محددًا للقاء مثل المقهى المجاور للبوابة، واتفقا على من سيتابع أي تأخير.',
             'قبل الصعود إلى الطائرة، احفظا العنوان وطريقًا بديلًا إذا فاتكما القطار. اتفقا على من سيحضر العشاء لتتفرّغا لقضاء الأمسية الأولى معًا.'),
            'تعرّفا على مقارنة رحلات الطيران والحجوزات وقوائم الأمتعة'),
        'es': Example(
            'Lista para visitar a tu pareja a distancia',
            '¿Preparáis una visita en una relación a distancia? Comparad el coste total de dos vuelos y organizad la recogida, los posibles retrasos y la primera noche.',
            '¿Qué vuelo sale más barato si contamos el traslado?',
            ('Antes de reservar, comparad dos vuelos del mismo día. El de 140 dólares llega después del último tren y exige un taxi de 45. El de 160 llega a tiempo para coger el tren de 8 dólares. Al llegar antes ahorráis 17 dólares.',
             'El día anterior, anotad el número de vuelo, la hora local de llegada y la terminal. Elegid un punto de encuentro, como la cafetería junto a la salida de llegadas, y decidid quién comprobará los retrasos.',
             'Antes de embarcar, guardad la dirección y una ruta alternativa por si perdéis el tren. Decidid quién traerá la cena para disfrutar de la primera noche juntos.'),
            'Cómo comparar vuelos y organizar reservas y equipaje'),
        'fr': Example(
            'Comment organiser ses retrouvailles à distance',
            'Comparez le coût total de deux vols pour vos retrouvailles. Préparez le trajet depuis l’aéroport, une solution en cas de retard et la première soirée.',
            'Quel vol revient le moins cher, trajet compris ?',
            ('Comparez deux vols le même jour. Le billet à 140 dollars impose de prendre un taxi à 45 dollars après le dernier train. Le vol à 160 dollars arrive assez tôt pour prendre le train à 8 dollars. Vous économisez 17 dollars en arrivant plus tôt.',
             'La veille, notez le numéro du vol, l’heure locale d’arrivée et le terminal. Choisissez un lieu précis, comme le café près de la sortie des arrivées, et décidez qui vérifiera les retards.',
             'Avant d’embarquer, enregistrez l’adresse et un autre itinéraire au cas où vous rateriez le train. Convenez de qui apportera le dîner pour profiter de votre première soirée ensemble.'),
            'Comment comparer les vols et organiser les réservations et les bagages'),
        'de': Example(
            'Checkliste für den Besuch in einer Fernbeziehung',
            'Vergleicht die Gesamtkosten zweier Flüge. Plant die Abholung am Flughafen, eine Alternative bei Verspätung und euren ersten gemeinsamen Abend.',
            'Welcher Flug ist mit der Fahrt nach Hause günstiger?',
            ('Vergleicht zwei Flüge am selben Tag. Beim Flug für 140 Dollar ist der letzte Zug schon weg und das Taxi kostet 45 Dollar. Beim früheren Flug für 160 Dollar erreicht ihr den Zug für 8 Dollar. So spart ihr 17 Dollar.',
             'Tragt am Vortag Flugnummer, Ankunftszeit vor Ort und Terminal ein. Wählt einen genauen Treffpunkt, etwa das Café am Ausgang der Ankunftshalle. Legt fest, wer auf Verspätungen achtet.',
             'Speichert vor dem Einsteigen die Adresse und eine Alternative, falls ihr den Zug verpasst. Klärt, wer das Abendessen mitbringt, damit ihr den ersten gemeinsamen Abend genießen könnt.'),
            'So vergleicht ihr Flüge und organisiert Buchungen und Packlisten'),
    }),
    'guide-surprise-budgets': ('occasions', {
        'en': Example(
            'How to plan a surprise birthday gift on a budget',
            'Try a $60 birthday budget with two gift ideas, delivery and a card. Keep the details private and choose a backup if shipping costs change.',
            'What can I spend on a birthday gift with $60?',
            ('Set aside $8 for delivery and $4 for a card. That leaves $48 for the gift. Write down two ideas, such as a $42 photo book and a $34 framed print.',
             'If express delivery raises shipping to $16, the book brings the total to $62. The framed print comes to $54, leaving $6 to spare.',
             'Set a private reminder for the last day you can order with standard delivery. Check the final price before paying and record only the gift you actually bought as an expense.'),
            'See how to plan gifts and track an occasion budget'),
        'ar': Example(
            'كيف تخطّط لهدية عيد ميلاد مفاجئة بميزانية محدودة؟',
            'جرّب ميزانية قدرها ٦٠ دولارًا لعيد ميلاد تشمل الهدية والتوصيل والبطاقة. قارن فكرتين واحتفظ بالمفاجأة لنفسك حتى يحين موعدها.',
            'كم يتبقّى للهدية من ميزانية قدرها ٦٠ دولارًا؟',
            ('خصّص ٨ دولارات للتوصيل و٤ للبطاقة، فيتبقى ٤٨ دولارًا للهدية. دوّن فكرتين مثل ألبوم صور بسعر ٤٢ دولارًا وصورة في إطار بسعر ٣٤ دولارًا.',
             'إذا ارتفعت تكلفة التوصيل السريع إلى ١٦ دولارًا، تصبح التكلفة الإجمالية مع الألبوم ٦٢ دولارًا. أما الصورة فتبلغ تكلفتها مع التوصيل والبطاقة ٥٤ دولارًا ويتبقى معك ٦ دولارات.',
             'اضبط تذكيرًا خاصًا بآخر يوم للطلب بالتوصيل العادي. راجع السعر النهائي قبل الدفع وسجّل ضمن المصروفات الهدية التي اشتريتها فقط.'),
            'تعرّف على تخطيط الهدايا ومتابعة ميزانية المناسبة'),
        'es': Example(
            'Cómo organizar una sorpresa de cumpleaños con poco dinero',
            'Prueba un presupuesto de 60 dólares para el regalo, el envío y la tarjeta. Compara dos ideas en privado y ten otra opción si sube el coste del envío.',
            '¿Cuánto puedo gastar en el regalo si tengo 60 dólares?',
            ('Reserva 8 dólares para el envío y 4 para la tarjeta. Te quedan 48 para el regalo. Apunta dos ideas, por ejemplo un álbum de 42 dólares y una foto enmarcada de 34.',
             'Si el envío urgente cuesta 16 dólares, con el álbum el total sube a 62. Con la foto enmarcada pagas 54 y te sobran 6.',
             'Crea un recordatorio privado para el último día en que puedas pedir el envío normal. Comprueba el precio final antes de pagar y apunta como gasto solo el regalo que compres.'),
            'Cómo elegir regalos y controlar el presupuesto de una celebración'),
        'fr': Example(
            'Quel budget prévoir pour un cadeau surprise ?',
            'Préparez un anniversaire avec 60 dollars pour le cadeau, la livraison et la carte. Comparez deux idées en privé en cas de hausse des frais de port.',
            'Sur 60 dollars, combien reste-t-il pour le cadeau ?',
            ('Réservez 8 dollars pour la livraison et 4 pour la carte. Il reste 48 dollars pour le cadeau. Notez deux idées, par exemple un album photo à 42 dollars et une photo encadrée à 34.',
             'Si la livraison express coûte 16 dollars, la facture avec l’album passe à 62 dollars. Avec la photo encadrée, le total est de 54 dollars et il vous reste 6 dollars.',
             'Créez un rappel privé pour le dernier jour où vous pourrez commander en livraison standard. Vérifiez le prix final avant de payer et ne comptabilisez que le cadeau acheté.'),
            'Comment choisir les cadeaux et suivre le budget d’une fête'),
        'de': Example(
            'Ein Überraschungsgeschenk mit festem Budget planen',
            'Plane mit 60 Dollar für Geburtstagsgeschenk, Versand und Karte. Vergleiche zwei Ideen für dich allein und behalte eine Alternative für teureren Versand.',
            'Wie viel von 60 Dollar bleibt für das Geschenk?',
            ('Lege 8 Dollar für den Versand und 4 für die Karte zurück. So bleiben 48 Dollar für das Geschenk. Notiere zwei Ideen, etwa ein Fotobuch für 42 Dollar und ein gerahmtes Foto für 34.',
             'Kostet der Expressversand 16 Dollar, kommst du mit dem Buch auf 62 Dollar. Beim gerahmten Foto zahlst du insgesamt 54 Dollar und hast noch 6 Dollar übrig.',
             'Richte eine private Erinnerung für den letzten Bestelltag mit Standardversand ein. Prüfe vor dem Bezahlen den Endpreis und trage nur das tatsächlich gekaufte Geschenk als Ausgabe ein.'),
            'So planst du Geschenke und behältst das Budget im Blick'),
    }),
}
