"""Makes the other timer pages and sitemap.xml from index.html. Run after every change to index.html: python3 build.py"""
import re

BASE = 'https://otmane-elb.github.io/voltrepo/'
DOCTOR = 'New to hard exercise, or have a health condition? Ask a doctor first.'
# slug: (title, description, h1, subtitle, work, rest, rounds, heading, [(question, answer)])
PAGES = {
    '4-minute-tabata-workout': (
        '4-Minute Tabata Workout at Home, No Equipment + Timer | Voltrepo',
        'A 4-minute Tabata workout with no equipment: 4 moves, twice, 20 seconds on and 10 off. The timer names every move. Easier versions included.',
        '4-minute Tabata workout, no equipment', 'Four moves, twice. Press start and the timer tells you what comes next.', 20, 10, 8,
        'Before you press start', [
            ('How does it work?', 'Work for 20 seconds, rest for 10, eight times. You go through the four moves once, then once more. It takes 3 minutes and 50 seconds, because nobody needs a rest after the last one.'),
            ('Is it too hard for a beginner?', 'Not with the easier versions above. Nobody is counting how many you do, so go at the speed you can keep for 20 seconds. Warm up for a few minutes first: walk on the spot, circle your arms, do some slow squats.'),
            ('Are 4 minutes enough?', 'It is a good start on a day when you would otherwise do nothing. It does not replace a whole week of moving. When it gets easy, rest for two minutes and do it again.'),
            ('Can I do it every day?', 'Give your legs a day off after a hard one, above all in the first weeks. Three days a week that you keep beat seven that you quit.'),
            ('What if my neighbours live below me?', 'Do all four easier versions. None of them has a jump.')]),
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
    '30-day-plank-challenge': (
        '30-Day Plank Challenge: Free Chart and Timer | Voltrepo',
        'Free 30-day plank challenge with a built-in timer. From 20 seconds on day 1 to 2 minutes on day 29. Tick off your days, no sign-up.',
        '30-day plank challenge', 'Day 1 is 20 seconds. Day 30 is your problem.', 20, 0, 1,
        'Before you start', [
            ('How does the challenge work?', 'One plank a day. The timer above is already set to your next day. Tick the day when you are done and come back tomorrow. This page remembers your days on this device.'),
            ('How do I hold a good plank?', 'Elbows under your shoulders, body in one straight line, belly tight, and keep breathing. Stop when your hips drop or your lower back hurts.'),
            ('What if I miss a day or cannot finish?', 'Do the same day again. Two shorter holds with a short break also count. Planks on your knees are a good way in.'),
            ('Why does it stop at 2 minutes?', 'Holding longer mostly trains your patience. When 2 minutes feels fine, a harder plank does more than a longer one.'),
            ('What happens on day 30?', 'No target: hold as long as you can. The Voltrepo app for Android counts up while you hold, saves your best time and lets you dare a friend to beat it.')]),
}


def sub(text, pattern, new):
    out, n = re.subn(pattern, lambda _: new, text, flags=re.S)
    assert n == 1, (n, pattern)
    return out


# Seconds per day of the 30-day challenge; 0 = rest day. Day 30 is a free hold in the app.
DAYS = [20, 20, 25, 30, 30, 0, 35, 40, 45, 45, 50, 0, 55, 60, 60, 70, 70, 0, 75, 80, 85, 90, 90, 0, 95, 100, 105, 110, 120]
CHALLENGE = '''  <section id="days">
    <h2>Your 30 days</h2>
    <p id="next" role="status"></p>
    <div class="days">%s</div>
    <h3>No phone on the mat? Save the chart</h3>
    <p>Print it, or make it your lock screen.</p>
    <a class="chart" href="img/30-day-plank-challenge-chart.jpg" download><img src="img/30-day-plank-challenge-chart.jpg" width="1080" height="1350" loading="lazy" alt="30-day plank challenge chart, from 20 seconds on day 1 to 2 minutes on day 29"><span class="cta small">Save the chart</span></a>
  </section>
''' % ''.join(f'<label><input type="checkbox" data-s="{s}"><b>Day {n}</b><span>{t}</span></label>' for n, s, t in
              [(n, s, 'rest' if not s else f'{s} sec' if s < 60 else f'{s // 60}:{s % 60:02d}') for n, s in enumerate(DAYS, 1)] + [(30, 0, 'max hold')])
WORKOUT = '''  <section>
    <h2>Do it with the video</h2>
    <p>All 8 rounds with a big clock and a voice that says what comes next. 4 minutes 20 in total.</p>
    <iframe class="video" src="https://www.youtube-nocookie.com/embed/19hnESNzogM" title="4 Minute Tabata Workout at Home" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>
  </section>
  <section>
    <h2>The four moves</h2>
    <h3 data-move="Burpees">1. Burpees</h3>
    <p>Hands down, legs back, legs in, jump up. Land soft and bend your knees. Easier: step back one foot at a time and stand up without the jump.</p>
    <h3 data-move="Jump squats">2. Jump squats</h3>
    <p>Sit back as if there were a chair, then jump. Keep your knees over your toes. Easier: normal squats.</p>
    <h3 data-move="High knees">3. High knees</h3>
    <p>Run on the spot, knees up to your hips. Stand tall and stay light. Easier: march.</p>
    <h3 data-move="Mountain climbers">4. Mountain climbers</h3>
    <p>Hands under your shoulders, hips low, pull one knee in after the other. Easier: step, do not run.</p>
  </section>
'''
CHALLENGE_CSS = '''.days{display:grid;grid-template-columns:repeat(auto-fill,minmax(92px,1fr));gap:10px;margin-top:18px}
.days label{position:relative;display:grid;gap:2px;justify-items:center;background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:12px 6px;cursor:pointer}
.days input{width:20px;height:20px;accent-color:var(--done)}.days span{color:var(--dim);font-size:.9rem}
.chart{display:inline-grid;gap:14px;justify-items:center;margin-top:12px;text-decoration:none}.chart img{width:min(100%,360px);height:auto;border-radius:14px;border:1px solid var(--line)}
.days label:has(:checked){border-color:var(--done)}.days label:has(:checked) b{color:var(--done)}
</style>'''
CHALLENGE_JS = '''<script>
const days = [...document.querySelectorAll('.days input')];
let ticked = [];
try { ticked = JSON.parse(localStorage.getItem('plank30')) || []; } catch { /* no storage: the page still works for today */ }
days.forEach((d, i) => { d.checked = !!ticked[i]; d.onchange = nextDay; });
function nextDay() {
  try { localStorage.setItem('plank30', JSON.stringify(days.map((d) => d.checked))); } catch { /* same */ }
  const i = days.findIndex((d) => !d.checked), secs = i < 0 ? 0 : +days[i].dataset.s;
  $('next').textContent = i < 0 ? 'All 30 days done. Your floor misses you already.'
    : i === 29 ? 'Day 30: hold as long as you can.' : secs ? `Next: day ${i + 1}, ${clock(secs)}. The timer is set.` : `Next: day ${i + 1}, a rest day. Tick it and enjoy.`;
  if (secs && !ticker && !elapsed) { inputs[0].value = secs; inputs[1].value = 0; inputs[2].value = 1; showSetup(); }
}
nextDay();
</script>
</body>'''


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
    if 'plank' in slug:
        page = sub(page, r'<img src="img/s2.jpg"(.*?)alt=".*?">',
                   '<img src="img/s7.jpg" width="540" height="960" loading="lazy" alt="Voltrepo plank challenge showing a new record of 1:11">')
    if slug == '30-day-plank-challenge':
        page = sub(page, r'  <section class="app">', CHALLENGE + '\n  <section class="app">')
        page = sub(page, r'</style>', CHALLENGE_CSS)
        page = sub(page, r'</body>', CHALLENGE_JS)
    if slug == '4-minute-tabata-workout':
        page = sub(page, r'  <section class="app">', WORKOUT + '\n  <section class="app">')
        page = sub(page, r'</style>', '.video{display:block;width:100%;max-width:760px;aspect-ratio:16/9;height:auto;margin-top:18px;border:0;border-radius:14px}\n</style>')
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

# Translated copies of the 30-day challenge. The timer and app texts come from LANGS above.
CHALLENGES = {
    'es': ('reto-plancha-30-dias', [
        ('30-Day Plank Challenge: Free Chart and Timer | Voltrepo', 'Reto de plancha de 30 días: tabla y cronómetro gratis | Voltrepo'),
        ('Free 30-day plank challenge with a built-in timer. From 20 seconds on day 1 to 2 minutes on day 29. Tick off your days, no sign-up.', 'Reto de plancha de 30 días gratis y con cronómetro. De 20 segundos el día 1 a 2 minutos el día 29. Marca tus días, sin registro.'),
        ('Day 1 is 20 seconds. Day 30 is your problem.', 'El día 1 son 20 segundos. El día 30 es problema tuyo.'),
        ('Your 30 days', 'Tus 30 días'), ('<b>Day ', '<b>Día '), ('<span>rest</span>', '<span>descanso</span>'), (' sec</span>', ' s</span>'), ('max hold', 'al máximo'),
        ('All 30 days done. Your floor misses you already.', 'Los 30 días hechos. El suelo ya te echa de menos.'),
        ('Day 30: hold as long as you can.', 'Día 30: aguanta todo lo que puedas.'),
        ('Next: day ${i + 1}, ${clock(secs)}. The timer is set.', 'Siguiente: día ${i + 1}, ${clock(secs)}. El cronómetro está listo.'),
        ('Next: day ${i + 1}, a rest day. Tick it and enjoy.', 'Siguiente: día ${i + 1}, descanso. Márcalo y disfruta.'),
        ('Voltrepo plank challenge showing a new record of 1:11', 'Reto de plancha de Voltrepo con un nuevo récord de 1:11'),
        ('Before you start', 'Antes de empezar'),
        ('No phone on the mat? Save the chart', '¿Sin móvil en la esterilla? Guarda la tabla'), ('Print it, or make it your lock screen.', 'Imprímela o ponla como pantalla de bloqueo.'), ('>Save the chart<', '>Guardar la tabla<'),
        ('30-day-plank-challenge-chart.jpg', 'reto-plancha-30-dias.jpg'), ('30-day plank challenge chart, from 20 seconds on day 1 to 2 minutes on day 29', 'Tabla del reto de plancha de 30 días, de 20 segundos el día 1 a 2 minutos el día 29'),
        ('How does the challenge work?', '¿Cómo funciona el reto?'),
        ('One plank a day. The timer above is already set to your next day. Tick the day when you are done and come back tomorrow. This page remembers your days on this device.', 'Una plancha al día. El cronómetro de arriba ya está puesto en tu próximo día. Marca el día al terminar y vuelve mañana. Esta página recuerda tus días en este dispositivo.'),
        ('How do I hold a good plank?', '¿Cómo se hace bien una plancha?'),
        ('Elbows under your shoulders, body in one straight line, belly tight, and keep breathing. Stop when your hips drop or your lower back hurts.', 'Codos debajo de los hombros, cuerpo en línea recta, abdomen apretado y sin dejar de respirar. Para si se te cae la cadera o te duele la zona lumbar.'),
        ('What if I miss a day or cannot finish?', '¿Y si me salto un día o no llego?'),
        ('Do the same day again. Two shorter holds with a short break also count. Planks on your knees are a good way in.', 'Repite el mismo día. También valen dos planchas más cortas con una pausa. Apoyar las rodillas es una buena forma de empezar.'),
        ('Why does it stop at 2 minutes?', '¿Por qué acaba en 2 minutos?'),
        ('Holding longer mostly trains your patience. When 2 minutes feels fine, a harder plank does more than a longer one.', 'Aguantar más entrena sobre todo la paciencia. Cuando 2 minutos te resulten cómodos, una plancha más difícil sirve más que una más larga.'),
        ('30-day plank challenge', 'Reto de plancha de 30 días'),
        ('What happens on day 30?', '¿Qué pasa el día 30?'),
        ('No target: hold as long as you can. The Voltrepo app for Android counts up while you hold, saves your best time and lets you dare a friend to beat it.', 'Sin objetivo: aguanta todo lo que puedas. La app Voltrepo para Android cuenta mientras aguantas, guarda tu mejor tiempo y te deja retar a un amigo a superarlo.'),
    ]),
    'pt-BR': ('desafio-prancha-30-dias', [
        ('30-Day Plank Challenge: Free Chart and Timer | Voltrepo', 'Desafio da prancha 30 dias: tabela e cronômetro grátis | Voltrepo'),
        ('Free 30-day plank challenge with a built-in timer. From 20 seconds on day 1 to 2 minutes on day 29. Tick off your days, no sign-up.', 'Desafio da prancha de 30 dias grátis e com cronômetro. De 20 segundos no dia 1 a 2 minutos no dia 29. Marque seus dias, sem cadastro.'),
        ('Day 1 is 20 seconds. Day 30 is your problem.', 'O dia 1 são 20 segundos. O dia 30 é problema seu.'),
        ('Your 30 days', 'Seus 30 dias'), ('<b>Day ', '<b>Dia '), ('<span>rest</span>', '<span>descanso</span>'), (' sec</span>', ' s</span>'), ('max hold', 'no máximo'),
        ('All 30 days done. Your floor misses you already.', '30 dias completos. O chão já está com saudade de você.'),
        ('Day 30: hold as long as you can.', 'Dia 30: aguente o máximo que puder.'),
        ('Next: day ${i + 1}, ${clock(secs)}. The timer is set.', 'Próximo: dia ${i + 1}, ${clock(secs)}. O cronômetro está pronto.'),
        ('Next: day ${i + 1}, a rest day. Tick it and enjoy.', 'Próximo: dia ${i + 1}, descanso. Marque e aproveite.'),
        ('Voltrepo plank challenge showing a new record of 1:11', 'Desafio da prancha do Voltrepo com um novo recorde de 1:11'),
        ('Before you start', 'Antes de começar'),
        ('No phone on the mat? Save the chart', 'Sem celular no tapete? Salve a tabela'), ('Print it, or make it your lock screen.', 'Imprima ou use como tela de bloqueio.'), ('>Save the chart<', '>Salvar a tabela<'),
        ('30-day-plank-challenge-chart.jpg', 'desafio-prancha-30-dias.jpg'), ('30-day plank challenge chart, from 20 seconds on day 1 to 2 minutes on day 29', 'Tabela do desafio da prancha de 30 dias, de 20 segundos no dia 1 a 2 minutos no dia 29'),
        ('How does the challenge work?', 'Como funciona o desafio?'),
        ('One plank a day. The timer above is already set to your next day. Tick the day when you are done and come back tomorrow. This page remembers your days on this device.', 'Uma prancha por dia. O cronômetro acima já está no seu próximo dia. Marque o dia quando terminar e volte amanhã. Esta página lembra seus dias neste aparelho.'),
        ('How do I hold a good plank?', 'Como fazer uma boa prancha?'),
        ('Elbows under your shoulders, body in one straight line, belly tight, and keep breathing. Stop when your hips drop or your lower back hurts.', 'Cotovelos embaixo dos ombros, corpo em linha reta, abdômen firme e sem prender a respiração. Pare se o quadril cair ou se a lombar doer.'),
        ('What if I miss a day or cannot finish?', 'E se eu pular um dia ou não conseguir terminar?'),
        ('Do the same day again. Two shorter holds with a short break also count. Planks on your knees are a good way in.', 'Repita o mesmo dia. Duas pranchas mais curtas com uma pausa também contam. Apoiar os joelhos é um bom jeito de começar.'),
        ('Why does it stop at 2 minutes?', 'Por que para em 2 minutos?'),
        ('Holding longer mostly trains your patience. When 2 minutes feels fine, a harder plank does more than a longer one.', 'Aguentar mais treina principalmente a paciência. Quando 2 minutos ficarem fáceis, uma prancha mais difícil vale mais do que uma mais longa.'),
        ('30-day plank challenge', 'Desafio da prancha de 30 dias'),
        ('What happens on day 30?', 'O que acontece no dia 30?'),
        ('No target: hold as long as you can. The Voltrepo app for Android counts up while you hold, saves your best time and lets you dare a friend to beat it.', 'Sem meta: aguente o máximo que puder. O app Voltrepo para Android conta enquanto você aguenta, salva seu melhor tempo e deixa você desafiar um amigo a bater.'),
    ]),
}
EN = '30-day-plank-challenge'
english = open(f'{EN}.html', encoding='utf-8').read()
nav = re.search(r'<p class="more">.*?</p>', english).group(0)
english = english.replace(nav, '<!--nav-->')
versions = ''.join(f'\n<link rel="alternate" hreflang="{lang}" href="{BASE}{slug}.html">'
                   for lang, slug in [('en', EN), *((lang, slug) for lang, (slug, _) in CHALLENGES.items())])
for lang, slug, texts in [('en', EN, []), *((lang, slug, t) for lang, (slug, t) in CHALLENGES.items())]:
    page = english
    for old, new in texts:
        assert old in page, (lang, old)
        page = page.replace(old, new)
    for old, new in (LANGS[lang][1] if texts else []):
        page = page.replace(old, new)
    page = page.replace('<!--nav-->', nav)
    url = f'{BASE}{slug}.html'
    page = sub(page, r'<link rel="canonical" href=".*?">', f'<link rel="canonical" href="{url}">' + versions)
    page = sub(page, r'<meta property="og:url" content=".*?">', f'<meta property="og:url" content="{url}">')
    if texts:
        page = page.replace('<a class="logo" href="./">', f'<a class="logo" href="{LANGS[lang][0]}.html">')
    open(f'{slug}.html', 'w', encoding='utf-8').write(page)

urls = [BASE] + [f'{BASE}{s}.html' for s in [*PAGES, *(slug for slug, _ in LANGS.values()), *(slug for slug, _ in CHALLENGES.values())]]
open('sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                               + ''.join(f'  <url><loc>{u}</loc></url>\n' for u in urls) + '</urlset>\n')
