"""Ship rendered TEST videos (ep 901+, series TEST) into this repo + yt_queue.json (YouTube + an extra Instagram reel on the same date, SY 12/22).
Each meta/spec json carries its own KST `date` + `time` (00:15 test slot since SY 12/17). Files over 3.5 MB are re-encoded to
720x1280 to keep the repo small (it was 3.47 GB on 2026-12-17); smaller ones are copied as is. Usage: python3 scripts/ship_tests.py <render_out_dir> <specs_dir> [ep ...]"""
import json, os, subprocess, sys, glob
out, specs = sys.argv[1], sys.argv[2]; only = {int(x) for x in sys.argv[3:]}
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
q = json.load(open(f'{R}/yt_queue.json')); have = {x['ep'] for x in q}; n = 0
for mp4 in sorted(glob.glob(f'{out}/gaeguri_ep9[0-9][0-9].mp4')):
    ep = int(os.path.basename(mp4)[10:13])
    if ep in have or (only and ep not in only): continue
    s = json.load(open(f'{specs}/ep{ep:03d}.json'))
    rel = f"media/tests/ep{ep:03d}_{s['slug']}.mp4"; os.makedirs(f'{R}/media/tests', exist_ok=True)
    if os.path.getsize(mp4) <= 3.5e6: open(f'{R}/{rel}', 'wb').write(open(mp4, 'rb').read())
    else: subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', mp4, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '27',
                          '-vf', 'scale=720:1280', '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', f'{R}/{rel}'], check=True)
    srt = mp4[:-4] + '_ta.srt'
    if os.path.exists(srt): os.makedirs(f'{R}/subs', exist_ok=True); open(f'{R}/subs/gaeguri_ep{ep:03d}_ta.srt', 'w').write(open(srt).read())
    desc = s['yt_desc'] + '\n\nTamil subtitles: CC 👆 | More on Instagram: @gaeguribhai 🐸'
    q.append({'ep': ep, 'date': s['date'], 'time': s['time'], 'title': s['yt_title'], 'desc': desc, 'media': rel,
              'srt': f'subs/gaeguri_ep{ep:03d}_ta.srt', 'status': 'pending', 'series': 'TEST', 'test': True,
              'test_format': s.get('test_format', ''), 'reference': s.get('reference', ''), 'slug': s['slug'], 'win': bool(s.get('win'))})
    n += 1
    # Instagram too (SY 2026-12-22): an EXTRA test reel on the same date (ig_plan never moves test posts)
    sch = json.load(open(f'{R}/schedule.json'))
    # 12:45 WIN videos stay YouTube-only (SY 12/30 plan: Instagram = regular + test + the 20:15 WIN reel, max 3 a night)
    if not (s.get('win') and s.get('time') == '12:45') and not any(p.get('test') and p.get('ep') == ep for p in sch['posts']):
        lines = s['yt_desc'].split('\n'); tags = lines[-1] if lines[-1].startswith('#') else ''
        body = '\n'.join(lines[:-1] if tags else lines)
        sch['posts'].append({'id': f"{s['date']}-ep{ep}-test-{s['slug']}", 'date': s['date'], 'ep': ep, 'title': s['yt_title'],
                             'media': [rel], 'cover_ms': 600, 'approved': True, 'test': True, 'win': bool(s.get('win')),
                             'caption': f"{body}\n\nகொரியா 🇰🇷 x இந்தியா 🇮🇳 — Gaeguri Bhai 🐸\n\n{tags} #IndianReels #Kodaikanal".strip()})
        sch['posts'].sort(key=lambda p: (p['date'], 0 if p.get('type') == 'card' else 1, 1 if p.get('test') else 0))
        json.dump(sch, open(f'{R}/schedule.json', 'w'), ensure_ascii=False, indent=1)
q.sort(key=lambda x: (x['date'], x.get('time', '22:00')))
json.dump(q, open(f'{R}/yt_queue.json', 'w'), ensure_ascii=False, indent=1)
print('shipped tests', n)
