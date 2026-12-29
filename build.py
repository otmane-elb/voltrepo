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
    page = sub(page, r'<h1>.*?</h1>', f'<h1>{h1}</h1>')
    page = sub(page, r'<p class="sub">.*?</p>', f'<p class="sub">{tagline}</p>')
    for name, value in (('work', work), ('rest', rest), ('rounds', rounds)):
        page = sub(page, rf'(?<=<input id="{name}" type="number" inputmode="numeric" )(min="\d+" max="\d+") value="\d+"',
                   re.search(rf'<input id="{name}" .*?(min="\d+" max="\d+")', src).group(1) + f' value="{value}"')
    body = ''.join(f'    <h3>{q}</h3>\n    <p>{a}</p>\n' for q, a in faq)
    page = sub(page, r'<section id="about">.*?</section>',
               f'<section id="about">\n    <h2>{heading}</h2>\n{body}    <p>{DOCTOR}</p>\n  </section>')
    open(f'{slug}.html', 'w', encoding='utf-8').write(page)

urls = [BASE] + [f'{BASE}{s}.html' for s in PAGES]
open('sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                               + ''.join(f'  <url><loc>{u}</loc></url>\n' for u in urls) + '</urlset>\n')
