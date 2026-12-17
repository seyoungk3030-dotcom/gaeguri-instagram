# Gaeguri Bhai TEST LAB (SY 2026-12-17)

SY: "비슷한 계정 중 좋아요·조회수·팔로워 많은 계정들의 포맷을 그대로 가져와서, 개구리바이 캐릭터는 살려서 테스트로 올려보자.
하루 5개: 기존 2개(16:30, 22:00)는 원래 것, 나머지 3개는 여러 레퍼런스 테스트. 터지기 시작하면 그 포맷으로 조금씩 바꿔 나간다."

## Slots (YouTube only; Instagram stays 1 reel/day)
Regular: 16:30 + 22:00 KST (yt_plan.py, priority.json). TEST: 12:45, 20:15, 00:15 KST (= 09:15 / 16:45 / 20:45 IST, India phone peaks:
morning commute, pre-evening, after-dinner). Test entries in yt_queue.json: `test: true`, `series: "TEST"`, `test_format`, ep 901+,
fixed date/time (yt_plan never moves them). Media in media/tests/ (720x1280, ~1.6 MB — repo was 3.47 GB on 12/17, keep it small).
Rotate each format through all three test slots so slot and format effects can be told apart.

## Formats in round 1 (ep 901-921, 12/18 20:15 .. 12/25 12:45) and their reference
- F1-hindi-to-korean-30s — "Hindi aati hai? 30 sec mein Korean": build Korean phrases from Hindi sounds (ref: Korean influencers
  Jeongwon and Jiwon @korean.g1, viral reels covered by India TV / DNA / NextShark).
- F2-accent-shock — Korean asks in Korean, frog answers in Tamil / desi Hindi (ref: @40kahani "Korean boy Bihari accent", 194K IG).
- F3-twist-understands — people talk about the frog thinking he can't understand, twist reply (ref: viral "he replied in perfect
  Korean" India-travel short; JinJung brothers style Hindi skits, 170K IG).
- F4-family-words — nani/dadi, mama/chacha, bua/mausi in Korean (ref: "Desi Korean" family shorts 100K+, our own family-word eps avg 577).
- F5-korea-normal-vs-india — one Korean word + Korea habit vs Indian twist (ref: @korean.g1 Korea vs India office-dinner reel).
- F6-quiz-99-percent — "99% galat" A/B/C quiz with 3-2-1 countdown (ref: comment-bait quiz shorts).
- F7-top3-listicle — fast "3 cheezein" countdown (ref: listicle / countdown shorts format).

## Measuring (YouTube run, every weekday 15:41 run, ~1 page read)
Open https://studio.youtube.com/channel/UCSRpEJb17BwqbM6RAPizHJg/videos/short and read each row's video id + views (+ likes/comments
if shown). For every TEST video published in the last 7 days write/update analytics/tests.json:
`{"<ep>": {"format", "slot", "published", "views": {"<YYYY-MM-DD HH:MM>": n}, "likes", "comments"}}` and push.
Mondays (Part B) also read 계속 시청함 % and 구독자 for each test video.

## Deciding (TEST LAB production task, daily)
- Baseline = median 48 h views of regular videos in the same week (12/07-13: 22:00 ≈ 420, 16:30 ≈ 470).
- A test "starts to pop" (터지기 시작) at ≥ 2× baseline within 48 h, or ≥ 3 comments.
- Popping format → next batch makes 2-3 close VARIANTS of that exact video (same structure/hook, new topic; then change one element at
  a time: hook wording, length, CTA, voice) — that is the "조금씩 바꿔나가기" loop. Two popping variants → propose to SY to move it
  into the regular 16:30/22:00 slots (ask first).
- A format with all 3 variants < 0.5× baseline → drop it and replace with a NEW reference format (research similar big accounts again).
- Keep test slots filled at least 5 days ahead (the PC that uploads is off on weekends: by Friday cover through Tuesday).
- Log every decision in analytics/tests_log.md (date, what, why, numbers).
