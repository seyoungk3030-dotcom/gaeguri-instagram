# Gaeguri Bhai TEST LAB (SY 2026-12-17)

SY: "비슷한 계정 중 좋아요·조회수·팔로워 많은 계정들의 포맷을 그대로 가져와서, 개구리바이 캐릭터는 살려서 테스트로 올려보자."
SY (update, same day): "기존꺼를 빨리 소진해야 되니까 기존 4편은 그대로, 테스트는 1편. 테스트는 아예 다른 배경과 폰트 — 아예 새로운
포맷으로, 새로운 레퍼런스를 최대한 따라해서." -> Every test video copies ONE reference's LOOK as closely as possible (background,
fonts, layout, colours, editing rhythm, structure, hook, CTA). Only the frog (3D cut-out frames) stays. Never the lake template.
Never copy their footage, exact script text, logos or channel branding (use made-up names like "FROG NEWS").

## Slots (YouTube 00:15 KST + Instagram: SY 12/22 "테스트 인스타에도" — each test is also an EXTRA IG reel on the same date,
## posted in the 21:00-03:00 KST window next to the regular reel; ship_tests.py adds both)
Regular stock: 12:45, 16:30, 20:15, 22:00 KST from 12/19 (yt_plan.py). TEST: ONE a day at 00:15 KST (= 20:45 IST, India's
after-dinner phone peak). Test entries in yt_queue.json: `test: true`, `series: "TEST"`, `test_format`, `reference`, ep 901+,
fixed date/time (yt_plan never moves them). Media in media/tests/ (keep each file < 3.5 MB; repo was 3.47 GB on 12/17).

## WIN slot (SY 2026-12-22)
SY: "잘 나온 테스트가 있으면 그 포맷으로 만들어서 하루에 하나씩 추가해서 올려보자." -> one EXTRA Short a day at 23:15 KST
(`test: true`, `win: true`; Instagram: extra reel the next day) = a close variant of the current winner. The 00:15 TEST slot keeps
trying NEW reference looks. Current winner: S1 notebook lesson (ep901: 926 views / 9 likes vs regular median 184, 12/21).
Candidate: S5 would-you-rather (ep905: 299 views in 12 h, 12/22) — if it holds ≥ 2× at 48 h it becomes a second WIN format
(alternate the two in the WIN slot). Keep the WIN slot filled 5 days ahead. If the WIN format's last 3 variants all fall below the
regular median, tell SY and fall back to the next best test format.

## 2026-12-30 plan (SY: "그래 그렇게 해")
Regular stock back to TWO a day (16:30, 22:00) from 2027-01-01 — at 4 a day the regular median fell to 36 views (12/22-27).
WIN slots move to 12:45 and 20:15 KST from 1/1: 12:45 = S5 would-you-rather variants (ep905 1,066), 20:15 = S9 POV-meme variants
(ep915 1,091). The 23:15 WIN slot ends after 2027-01-04 (already-scheduled 23:15 entries stay). TEST stays at 00:15.
Instagram: regular + test + the 20:15 WIN reel (12:45 WIN is YouTube-only). The 38 regular videos already scheduled on 12:45/20:15
after 1/1 are flagged `resched` and move to 16:30/22:00 slots in Studio over the next runs.

## How tests are made
Renderer: gaeguri-studio/kit/tests/styles/engine2.py (PIL frames + edge-tts voices via the factory's gen.make_voices + ffmpeg).
One module per style (t1_notebook.py, t2_chat.py, t3_news.py, t4_quiz.py ...) defines BEATS and build(T, total) -> background,
timed elements, frog track. Fonts in kit/tests/fonts (more from raw.githubusercontent.com/google/fonts). Meta per test in
kit/tests/meta/epNNN.json (ep, date, time, slug, test_format, reference, style_script, yt_title, yt_desc).
Ship: python3 scripts/ship_tests.py <dir with gaeguri_epNNN.mp4 + _ta.srt> <meta dir>.

## Round 1 (one new look each)
- 901 12/19 S1-notebook-lesson — lined notebook, handwritten ink (Kalam/Gaegu), red circles, sticky-note CTA. Ref: Korean creators
  teaching Korean through Hindi sounds (Jeongwon; Jiwon @korean.g1 — viral, covered by India TV / DNA / NextShark).
- 902 12/20 S2-chat-story — chat screen, typing dots, message tones, twist reply. Ref: Indian chat-story reels + @40kahani surprise.
- 903 12/21 S3-breaking-news — TV studio, BREAKING banner, lower thirds, ticker, frog anchor. Ref: Hindi news-parody shorts.
- 904 12/22 S4-quiz-99-fail — gradient, question card, A-D tiles, timer bar, reveal. Ref: "99% fail" comment-bait quiz shorts.

## Measuring (YouTube run, every weekday 15:41 run, ~1 page read)
Open https://studio.youtube.com/channel/UCSRpEJb17BwqbM6RAPizHJg/videos/short and read each row's video id + views (+ likes/comments
if shown). For every TEST video published in the last 7 days write/update analytics/tests.json:
`{"<ep>": {"format", "published", "views": {"<YYYY-MM-DD HH:MM>": n}, "likes", "comments"}}` and push.
Mondays (Part B) also read 계속 시청함 % and 구독자 for each test video.

## Deciding (TEST LAB production task, daily)
- Baseline = median 48 h views of regular videos in the same week (12/07-13: 22:00 ≈ 420, 16:30 ≈ 470).
- A test "starts to pop" (터지기 시작) at ≥ 2× baseline within 48 h, or ≥ 3 comments.
- Popping style → the next tests are close VARIANTS of it (same look and structure, new topic; then change ONE element at a time:
  hook wording, length, CTA, voice, colours) — the "조금씩 바꿔나가기" loop. Two popping variants -> propose to SY to make it the
  regular format (ask first).
- No pop -> next day a NEW reference look (research similar big accounts again: Korean-in-India, Korea-vs-India, learn Korean in
  Hindi, desi-Korean creators, big Hindi shorts formats). Don't repeat a look that flopped.
- Keep test slots filled at least 5 days ahead (the uploading PC is off on weekends: by Friday cover through Tuesday).
- Log every decision in analytics/tests_log.md (date, what, why, numbers).
