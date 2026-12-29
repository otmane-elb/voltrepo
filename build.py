"""Makes the other timer pages and sitemap.xml from index.html. Run after every change to index.html: python3 build.py"""
import re

BASE = 'https://otmane-elb.github.io/voltrepo/'
DOCTOR = 'New to hard exercise, or have a health condition? Ask a doctor first.'
# slug: (title, description, h1, subtitle, work, rest, rounds, heading, [(question, answer)])
PAGES = {
    'emom-timer': (
        'EMOM Timer Online: Free Every Minute Timer | Voltrepo',
        'Free online EMOM timer. A new round starts every minute on the minute, with a big countdown and sound cues. Set 5 to 50 minutes. No sign-up.',
        'Free online EMOM timer', 'Every minute, on the minute. It does not wait for you.', 60, 0, 15,
        'EMOM, quickly explained', [
            ('What does EMOM mean?', 'Every Minute On the Minute. You start a set when the minute starts, and whatever time is left is your rest. Work faster, rest longer.'),
            ('How many reps should I do?', 'Pick a number you can finish in 30 to 40 seconds. If you have less than 15 seconds of rest in the first five minutes, do fewer reps.'),
            ('A simple 15-minute EMOM', 'Minute 1: 10 squats. Minute 2: 8 push-ups. Minute 3: 6 burpees. Repeat five times.'),
            ('Can the minute be longer?', 'Yes. Set work to 90 for a round every minute and a half, or to 120 for every two minutes. Keep rest at 0.')]),
    'boxing-round-timer': (
        'Boxing Round Timer Online: Free 3 Minute Rounds | Voltrepo',
        'Free online boxing round timer. 3-minute rounds with 1 minute of rest, or set your own. Big countdown and sound cues for bag work, sparring and shadow boxing.',
        'Free online boxing round timer', 'Three minutes of regret, one minute to think about it.', 180, 60, 12,
        'Boxing rounds, quickly explained', [
            ('How long is a boxing round?', "Men's professional rounds last 3 minutes with 1 minute of rest, up to 12 rounds. Women's professional rounds usually last 2 minutes."),
            ('How many rounds should a beginner do?', 'Start with 3 or 4 rounds of 2 minutes on the bag. Set work to 120 and rest to 60, then add a round when the last one still looks tidy.'),
            ('Does it work for MMA and Muay Thai?', 'Yes. For MMA set 300 seconds of work and 60 of rest. For Muay Thai set 180 seconds of work and 120 of rest, 5 rounds.'),
            ('Will it warn me before the round ends?', 'Yes. It beeps on 3, 2 and 1, then plays a different sound for work and for rest.')]),
    '40-20-timer': (
        '40/20 Timer Online: 40 Seconds On, 20 Seconds Off | Voltrepo',
        'Free online 40/20 interval timer. 40 seconds of work, 20 seconds of rest, 10 rounds, or change any number. Big countdown and sound cues.',
        'Free 40/20 interval timer', '40 seconds on, 20 seconds off. The 20 feels shorter.', 40, 20, 10,
        '40/20 intervals, quickly explained', [
            ('What is a 40/20 workout?', 'You work for 40 seconds and rest for 20. Each round takes exactly one minute, so 10 rounds are 10 minutes.'),
            ('Is 40/20 easier than Tabata?', 'The pace is easier, the total work is longer. Tabata asks for all-out effort for 20 seconds. In a 40/20 you should still move well in the last round.'),
            ('A simple 10-minute 40/20', 'Squats, push-ups, reverse lunges, mountain climbers, plank. One round each, then go through the list again.'),
            ('What if 40 seconds is too long?', 'Try 30 seconds of work and 30 of rest first. Change the numbers under the start button.')]),
    'plank-timer': (
        'Plank Timer Online: Free Countdown With Rest | Voltrepo',
        'Free online plank timer with rest between sets. Start with 3 rounds of 45 seconds or set your own time. Big countdown you can read from the floor.',
        'Free online plank timer', 'The longest 45 seconds of your day.', 45, 30, 3,
        'Planks, quickly explained', [
            ('How long should I hold a plank?', 'As long as your back stays flat. For many beginners that is 20 to 30 seconds. Several short, clean sets beat one long, sagging one.'),
            ('Where should I put the phone?', 'On the floor between your hands, so you can read it without lifting your head.'),
            ('Why does my plank shake?', 'Your muscles are getting tired and hold less smoothly. A little shaking is normal. Stop when your hips drop or your lower back hurts.'),
            ('How do I keep track of my best plank?', 'The Voltrepo app for Android has a plank challenge: it counts up while you hold, saves your best time and lets you dare a friend to beat it.'),
            ('How do I get to a longer plank?', 'Add 5 seconds per set when all three sets feel steady. Set 50, then 55, then 60.')]),
}


def sub(text, pattern, new):
    out, n = re.subn(pattern, lambda _: new, text, flags=re.S)
    assert n == 1, (n, pattern)
    return out


src = open('index.html', encoding='utf-8').read()
for slug, (title, desc, h1, tagline, work, rest, rounds, heading, faq) in PAGES.items():
    url = f'{BASE}{slug}.html'
    page = sub(src, r'<title>.*?</title>', f'<title>{title}</title>')
    page = sub(page, r'<meta name="description" content=".*?">', f'<meta name="description" content="{desc}">')
    page = sub(page, r'<link rel="canonical" href=".*?">', f'<link rel="canonical" href="{url}">')
    page = sub(page, r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{h1}">')
    page = sub(page, r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{tagline}">')
    page = sub(page, r'<meta property="og:url" content=".*?">', f'<meta property="og:url" content="{url}">')
    page = re.sub(r'<link rel="alternate" hreflang.*?>\n', '', page)
    page = sub(page, r'<h1>.*?</h1>', f'<h1>{h1}</h1>')
    page = sub(page, r'<p class="sub">.*?</p>', f'<p class="sub">{tagline}</p>')
    for name, value in (('work', work), ('rest', rest), ('rounds', rounds)):
        page = sub(page, rf'(?<=<input id="{name}" type="number" inputmode="numeric" )(min="\d+" max="\d+") value="\d+"',
                   re.search(rf'<input id="{name}" .*?(min="\d+" max="\d+")', src).group(1) + f' value="{value}"')
    body = ''.join(f'    <h3>{q}</h3>\n    <p>{a}</p>\n' for q, a in faq)
    page = sub(page, r'<section id="about">.*?</section>',
               f'<section id="about">\n    <h2>{heading}</h2>\n{body}    <p>{DOCTOR}</p>\n  </section>')
    open(f'{slug}.html', 'w', encoding='utf-8').write(page)

# Translated copies of index.html: every English text on the left must exist there, or the build stops.
LANGS = {
    'es': ('temporizador-tabata', [
        ('<html lang="en">', '<html lang="es">'),
        ('<title>Tabata Timer Online: Free HIIT Interval Timer | Voltrepo</title>', '<title>Temporizador Tabata online: cronómetro HIIT gratis | Voltrepo</title>'),
        ('Free online Tabata and HIIT interval timer. 20 seconds of work, 10 seconds of rest, 8 rounds, or set your own. Big countdown, sound cues, no sign-up.', 'Temporizador Tabata y HIIT online y gratis. 20 segundos de trabajo, 10 de descanso, 8 rondas, o los tiempos que quieras. Cuenta atrás grande, sonidos y sin registro.'),
        ('<meta property="og:title" content="Free online Tabata timer">', '<meta property="og:title" content="Temporizador Tabata online y gratis">'),
        ('Press start. It counts the seconds, you do the burpees.', 'Pulsa empezar. Él cuenta los segundos, tú haces los burpees.'),
        ('Get the app', 'Descargar app'),
        ('<h1>Free online Tabata timer</h1>', '<h1>Temporizador Tabata online y gratis</h1>'),
        ('You do the burpees. It counts the seconds.', 'Tú haces los burpees. Él cuenta los segundos.'),
        ('>Every minute<', '>Cada minuto<'), ('>Plank<', '>Plancha<'), ('>Boxing<', '>Boxeo<'),
        ('>READY<', '>LISTO<'), ("'READY'", "'LISTO'"), ('>8 rounds<', '>8 rondas<'),
        ("'1 round' : `${v.rounds} rounds`", "'1 ronda' : `${v.rounds} rondas`"),
        ('>Start<', '>Empezar<'), ("openSetup('Start')", "openSetup('Empezar')"), ('>Reset<', '>Reiniciar<'),
        ('Work (sec)', 'Trabajo (s)'), ('Rest (sec)', 'Descanso (s)'), ('>Rounds<', '>Rondas<'),
        ('Total ${clock(totalSecs(plan) - plan[0].secs)}, plus 10 seconds to get ready', 'Total ${clock(totalSecs(plan) - plan[0].secs)}, más 10 segundos para prepararte'),
        ("prepare: 'GET READY', work: 'WORK', rest: 'REST'", "prepare: 'PREPÁRATE', work: 'TRABAJO', rest: 'DESCANSO'"),
        ('`Round ${now.round} of ', '`Ronda ${now.round} de '),
        ("'Pause'", "'Pausa'"), ("'Resume'", "'Seguir'"), ("openSetup('Again')", "openSetup('Otra vez')"),
        ("'DONE'", "'FIN'"), ("'You can lie down now'", "'Ya puedes tumbarte'"),
        ('Want it to call out the exercises?', '¿Quieres que te diga los ejercicios?'),
        ('This page counts. The Android app coaches.', 'Esta página cuenta. La app para Android te guía.'),
        ('A voice counts 3, 2, 1 and says the next exercise', 'Una voz en inglés cuenta 3, 2, 1 y dice el siguiente ejercicio'),
        ('Build routines with your own exercises, rounds and rests', 'Crea rutinas con tus ejercicios, rondas y descansos'),
        ('Keeps counting with the screen off', 'Sigue contando con la pantalla apagada'),
        ('Plank challenge: save your best time and dare a friend', 'Reto de plancha: guarda tu mejor tiempo y reta a un amigo'),
        ('14 languages, no account', 'En español, sin cuenta'),
        ('Get it on Google Play', 'Descárgala en Google Play'),
        ('Free, supported by ads. Android only for now: on iPhone, add this page to your home screen.', 'Gratis, con anuncios. Por ahora solo para Android: en iPhone, añade esta página a la pantalla de inicio.'),
        ('Voltrepo counting down air squats with a large ring', 'Voltrepo con la cuenta atrás de sentadillas en un anillo grande'),
        ('Voltrepo showing a rest period and the next exercise', 'Voltrepo durante un descanso, con el siguiente ejercicio'),
        ('Voltrepo routine editor with exercises, rounds and rest times', 'Editor de rutinas de Voltrepo con ejercicios, rondas y descansos'),
        ('Interval training, quickly explained', 'El entrenamiento por intervalos, en pocas palabras'),
        ('What is a Tabata?', '¿Qué es un Tabata?'),
        ('20 seconds of all-out work, 10 seconds of rest, 8 rounds. It is named after Dr Izumi Tabata, who studied it in Japan in 1996. It takes about 4 minutes and it is meant to be very hard.', '20 segundos a tope, 10 de descanso, 8 rondas. Lleva el nombre del doctor Izumi Tabata, que lo estudió en Japón en 1996. Dura unos 4 minutos y está pensado para ser muy duro.'),
        ('What should I do in the 20 seconds?', '¿Qué hago en los 20 segundos?'),
        ('One simple move you can repeat without thinking: squats, burpees, mountain climbers, push-ups or running on the spot. Stop when your form breaks, not when the clock says so.', 'Un movimiento sencillo que puedas repetir sin pensar: sentadillas, burpees, escaladores, flexiones o correr en el sitio. Para cuando pierdas la técnica, no cuando lo diga el reloj.'),
        ('Is Tabata the same as HIIT?', '¿Tabata es lo mismo que HIIT?'),
        ('Tabata is one kind of HIIT. HIIT means any workout that switches between hard effort and rest. 40 seconds on and 20 off is an easier place to start.', 'Tabata es un tipo de HIIT. HIIT es cualquier entrenamiento que alterna esfuerzo intenso y descanso. Para empezar es más fácil 40 segundos de trabajo y 20 de descanso.'),
        ('What does "every minute" mean?', '¿Qué significa «cada minuto»?'),
        ('Start a set at the top of each minute and rest for whatever is left. Try one burpee in minute one, two in minute two, and see which minute drops you.', 'Empieza una serie al comienzo de cada minuto y descansa lo que sobre. Prueba un burpee en el minuto uno, dos en el dos, y mira qué minuto te tumba.'),
        ('New to hard exercise, or have a health condition? Ask a doctor first.', '¿Eres principiante o tienes algún problema de salud? Consulta antes a un médico.'),
        ('More free timers', 'Más temporizadores gratis (en inglés)'),
    ]),
    'pt-BR': ('cronometro-tabata', [
        ('<html lang="en">', '<html lang="pt-BR">'),
        ('<title>Tabata Timer Online: Free HIIT Interval Timer | Voltrepo</title>', '<title>Cronômetro Tabata online: timer HIIT grátis | Voltrepo</title>'),
        ('Free online Tabata and HIIT interval timer. 20 seconds of work, 10 seconds of rest, 8 rounds, or set your own. Big countdown, sound cues, no sign-up.', 'Cronômetro Tabata e HIIT online e grátis. 20 segundos de exercício, 10 de descanso, 8 rodadas, ou os tempos que você quiser. Contagem grande, sons e sem cadastro.'),
        ('<meta property="og:title" content="Free online Tabata timer">', '<meta property="og:title" content="Cronômetro Tabata online e grátis">'),
        ('Press start. It counts the seconds, you do the burpees.', 'Aperte iniciar. Ele conta os segundos, você faz os burpees.'),
        ('Get the app', 'Baixar o app'),
        ('<h1>Free online Tabata timer</h1>', '<h1>Cronômetro Tabata online e grátis</h1>'),
        ('You do the burpees. It counts the seconds.', 'Você faz os burpees. Ele conta os segundos.'),
        ('>Every minute<', '>A cada minuto<'), ('>Plank<', '>Prancha<'), ('>Boxing<', '>Boxe<'),
        ('>READY<', '>PRONTO<'), ("'READY'", "'PRONTO'"), ('>8 rounds<', '>8 rodadas<'),
        ("'1 round' : `${v.rounds} rounds`", "'1 rodada' : `${v.rounds} rodadas`"),
        ('>Start<', '>Iniciar<'), ("openSetup('Start')", "openSetup('Iniciar')"), ('>Reset<', '>Reiniciar<'),
        ('Work (sec)', 'Exercício (s)'), ('Rest (sec)', 'Descanso (s)'), ('>Rounds<', '>Rodadas<'),
        ('Total ${clock(totalSecs(plan) - plan[0].secs)}, plus 10 seconds to get ready', 'Total ${clock(totalSecs(plan) - plan[0].secs)}, mais 10 segundos para se preparar'),
        ("prepare: 'GET READY', work: 'WORK', rest: 'REST'", "prepare: 'PREPARE-SE', work: 'EXERCÍCIO', rest: 'DESCANSO'"),
        ('`Round ${now.round} of ', '`Rodada ${now.round} de '),
        ("'Pause'", "'Pausar'"), ("'Resume'", "'Continuar'"), ("openSetup('Again')", "openSetup('De novo')"),
        ("'DONE'", "'FIM'"), ("'You can lie down now'", "'Agora pode deitar'"),
        ('Want it to call out the exercises?', 'Quer que ele diga os exercícios?'),
        ('This page counts. The Android app coaches.', 'Esta página conta. O app para Android orienta.'),
        ('A voice counts 3, 2, 1 and says the next exercise', 'Uma voz em inglês conta 3, 2, 1 e diz o próximo exercício'),
        ('Build routines with your own exercises, rounds and rests', 'Monte treinos com seus exercícios, rodadas e descansos'),
        ('Keeps counting with the screen off', 'Continua contando com a tela desligada'),
        ('Plank challenge: save your best time and dare a friend', 'Desafio da prancha: salve seu melhor tempo e desafie um amigo'),
        ('14 languages, no account', 'Em português, sem conta'),
        ('Get it on Google Play', 'Baixe no Google Play'),
        ('Free, supported by ads. Android only for now: on iPhone, add this page to your home screen.', 'Grátis, com anúncios. Por enquanto só para Android: no iPhone, adicione esta página à tela de início.'),
        ('Voltrepo counting down air squats with a large ring', 'Voltrepo com a contagem de agachamentos em um anel grande'),
        ('Voltrepo showing a rest period and the next exercise', 'Voltrepo durante o descanso, com o próximo exercício'),
        ('Voltrepo routine editor with exercises, rounds and rest times', 'Editor de treinos do Voltrepo com exercícios, rodadas e descansos'),
        ('Interval training, quickly explained', 'Treino intervalado, explicado rapidinho'),
        ('What is a Tabata?', 'O que é Tabata?'),
        ('20 seconds of all-out work, 10 seconds of rest, 8 rounds. It is named after Dr Izumi Tabata, who studied it in Japan in 1996. It takes about 4 minutes and it is meant to be very hard.', '20 segundos com tudo, 10 de descanso, 8 rodadas. O nome vem do doutor Izumi Tabata, que estudou o método no Japão em 1996. Leva cerca de 4 minutos e é para ser bem difícil.'),
        ('What should I do in the 20 seconds?', 'O que fazer nos 20 segundos?'),
        ('One simple move you can repeat without thinking: squats, burpees, mountain climbers, push-ups or running on the spot. Stop when your form breaks, not when the clock says so.', 'Um movimento simples que você repete sem pensar: agachamento, burpee, escalador, flexão ou corrida no lugar. Pare quando perder a técnica, não quando o relógio mandar.'),
        ('Is Tabata the same as HIIT?', 'Tabata é a mesma coisa que HIIT?'),
        ('Tabata is one kind of HIIT. HIIT means any workout that switches between hard effort and rest. 40 seconds on and 20 off is an easier place to start.', 'Tabata é um tipo de HIIT. HIIT é qualquer treino que alterna esforço intenso e descanso. Para começar, é mais fácil fazer 40 segundos de exercício e 20 de descanso.'),
        ('What does "every minute" mean?', 'O que significa "a cada minuto"?'),
        ('Start a set at the top of each minute and rest for whatever is left. Try one burpee in minute one, two in minute two, and see which minute drops you.', 'Comece uma série no início de cada minuto e descanse o tempo que sobrar. Tente um burpee no minuto um, dois no minuto dois, e veja qual minuto derruba você.'),
        ('New to hard exercise, or have a health condition? Ask a doctor first.', 'Está começando ou tem algum problema de saúde? Fale antes com um médico.'),
        ('More free timers', 'Mais cronômetros grátis (em inglês)'),
    ]),
}
alternates = f'<link rel="alternate" hreflang="en" href="{BASE}">' + ''.join(
    f'\n<link rel="alternate" hreflang="{lang}" href="{BASE}{slug}.html">' for lang, (slug, _) in LANGS.items())
assert alternates in src, 'index.html needs these lines in <head>:\n' + alternates
for lang, (slug, texts) in LANGS.items():
    url, page = f'{BASE}{slug}.html', src
    for old, new in texts:
        assert old in page, (lang, old)
        page = page.replace(old, new)
    page = sub(page, r'<link rel="canonical" href=".*?">', f'<link rel="canonical" href="{url}">')
    page = sub(page, r'<meta property="og:url" content=".*?">', f'<meta property="og:url" content="{url}">')
    page = page.replace('<a class="logo" href="./">', f'<a class="logo" href="{slug}.html">')
    open(f'{slug}.html', 'w', encoding='utf-8').write(page)

urls = [BASE] + [f'{BASE}{s}.html' for s in [*PAGES, *(slug for slug, _ in LANGS.values())]]
open('sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                               + ''.join(f'  <url><loc>{u}</loc></url>\n' for u in urls) + '</urlset>\n')
