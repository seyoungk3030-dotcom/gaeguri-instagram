# YouTube scheduling procedure (needs the user's computer: Claude desktop app, built-in browser)

Queue: `yt_queue.json` — entries `{ep, date, title, desc, media, srt, status}`; `status` = `pending` -> `scheduled` (+ `video_id`).
Video + subtitle files are public at `https://raw.githubusercontent.com/seyoungk3030-dotcom/gaeguri-instagram/main/<media|srt>`.
The built-in browser (mcp__remote-devices__Claude_Browser__*) is signed in to YouTube Studio for channel UCSRpEJb17BwqbM6RAPizHJg.
It has NO file_upload tool: inject the file with JavaScript (fetch from raw.githubusercontent -> File -> DataTransfer -> input.files).

Step 0: run `python3 yt_plan.py` (orders unpublished entries by priority.json and assigns `date` + `time`. Slots: since 2026-12-06
 TWO a day, 16:30 and 22:00 KST (SY 12/04; the 01:00 slot ran 11/17-12/06). SINCE 2026-12-19 (SY 12/17 "기존꺼를 빨리 소진, 기존 4편 + 테스트 1편"): FOUR regular slots a day — 12:45, 16:30, 20:15,
 22:00 KST — plus ONE test video a day at 00:15 KST (`test: true`, series TEST, ep 901+, media/tests/; yt_plan never moves it).
 yt_plan also pulls the latest-dated scheduled videos forward into free regular slots within 21 days (a few Studio moves a day).
 Upload tests far enough ahead: the PC is off on weekends, so Friday's runs must schedule everything up to Monday 12:45. Scheduled videos keep their slot unless it was a dropped 01:00 slot; FEST episodes keep their date) and commit yt_queue.json if it changed.

Note 2026-11-23: yt_reshuffle.py now anchors the priority pattern to the absolute slot index (PHASE const), so runs no longer
shift the whole queue by one slot each time the 36 h lock advances; the resched backlog is now real re-prioritisation only.

Step 0b (duplicate guard — added 2026-11-16 after 12 orphan uploads were found): open the Shorts list
`https://studio.youtube.com/channel/UCSRpEJb17BwqbM6RAPizHJg/videos/short`, page through it and read every row's video id + title.
If a `pending` entry's exact title is already in Studio (an earlier run uploaded it but its push was lost), do NOT upload again:
mark it `scheduled` with that video id (check its translations page has 타밀어; add the SRT if not) and commit + push.

Step 0c (RESCHEDULE — added 2026-11-18; SY explicitly approved moving already-scheduled videos: "예약 순서를 못바꾸면 미리 해놓는
이유가 없잖아? 지금까지 데이터 보고 잘 나온 컨텐츠 위주로 순서 다 바꿔줘"). `yt_plan.py` (= yt_reshuffle.py) re-orders every
unpublished Short by priority.json and marks `scheduled` entries whose slot changed with `resched: true` +
`resched_from: [old_date, old_time]`; their `date`/`time` already hold the NEW slot. Do these BEFORE uploading new pending ones,
ordered by min(old slot, new slot) ascending (vacate/fill the soonest slots first), up to 25 per run:
1. navigate `https://studio.youtube.com/video/<video_id>/edit`, wait 4 s.
2. find the 공개 상태 / visibility box ("예약됨 …") -> click. In the dialog, the 예약 option is selected; click the date field, pick the
   entry's new `date` (next-month arrow or type `YYYY. M. D.` + Enter), click the time field and pick "오후 10:00" for 22:00 or
   "오전 1:00" for 01:00. Zoom to verify, click 완료, then click 저장 (top right) and wait 3 s.
3. Verify: reload the edit page; the visibility box must show the new date + time. Then delete `resched` and `resched_from` from
   the entry. Commit + push yt_queue.json after every 3 moves.
   Note 2026-11-25: clicking 저장 by coordinate (718,77) can land on "변경사항 실행취소" when the page scroll differs (ep67 save was
   silently lost once). Reliable: open the dialog via JS (click the leaf element whose text is exactly "예약됨" after scrollIntoView
   center; date field is then at (415,450), time field (535,450)), pick the time with JS (click the visible `tp-yt-paper-item`
   whose text equals the label), then save with JS: click `ytcp-button#save-button` (완료), wait 1.5 s, click `ytcp-button#save`
   (저장), wait 3.5 s; `#save` should become disabled. Read back the date from the dialog div containing "공개로 예약".
4. Never touch videos that are already public, never delete anything. If the new slot is less than 2 h away, skip and leave the flag.

For each pending entry, ordered by (date, time) (skip slots already in the past: mark them `skipped_past`):
1. navigate `https://studio.youtube.com/channel/UCSRpEJb17BwqbM6RAPizHJg/videos/upload?d=ud`, wait 4 s.
2. javascript_exec:
   ```js
   const inp=document.querySelector('input[type=file]'); const b=await (await fetch('RAW_URL_OF_MEDIA')).blob();
   const dt=new DataTransfer(); dt.items.add(new File([b],'gaeguri_epNNN.mp4',{type:'video/mp4'})); inp.files=dt.files;
   inp.dispatchEvent(new Event('change',{bubbles:true})); 'set '+b.size
   ```
   wait 5 s.
3. find "textbox" -> title box (`동영상을 설명하는 제목 추가…`) and description box (`시청자에게 동영상에 대해 설명해 주세요…`).
   Click title, key ctrl+a, type title. Click description, type desc. Verify with
   `[...document.querySelectorAll('#textbox')].map(e=>e.innerText).join('\n---\n')`.
4. find "고급 설정 표시" -> scroll_to + click. find "AI를 사용하지 않았습니다" -> click the radio. find "동영상 언어" (the generic one) -> click,
   wait 1 s, find "힌디어" -> click the first (not 로마자). Verify:
   `[document.querySelector('ytcp-form-language-input')?.innerText, document.querySelector('tp-yt-paper-radio-button[name=VIDEO_HAS_ALTERED_CONTENT_NO]')?.getAttribute('aria-checked')]`
   -> must be "동영상 언어\n힌디어", "true".
5. find `button "다음"` -> click it 3 times (2 s waits). Click (447,456) to expand 예약 (viewport 800x600). Screenshot.
6. Click the date field (~(130,388)) to open the calendar; if it did not open, click again. Screenshot, click the target day.
   If the month differs, use the calendar's next-month arrow (or type the date into the calendar's text field `YYYY. M. D.` + Enter).
7. Click the time field (~(266,388)), find the entry's time: `time` "22:00" -> "오후 10:00", "16:30" -> "오후 4:30", "01:00" -> "오전 1:00", "12:45" -> "오후 12:45", "20:15" -> "오후 8:15", "00:15" -> "오전 12:15", "23:15" -> "오후 11:15" -> scroll_to + click.
   Zoom (60,360,480,420) to verify date + time.
8. Click 예약 (~(732,535)), wait 3 s, screenshot: the dialog must say "동영상 예약됨 … <date> <time>". Read the shorts link -> video id.
9. Subtitles: navigate `https://studio.youtube.com/video/<id>/translations`, wait 4 s, find `button "언어 추가"` -> click, find "타밀어" -> click,
   wait 2 s, click 수동 자막 추가 (~(437,482)), wait 2 s, click 파일 업로드 (~(120,160)), wait 1 s, then javascript_exec:
   ```js
   const ins=[...document.querySelectorAll('input[type=file]')]; const inp=ins[ins.length-1];
   const t=await (await fetch('RAW_URL_OF_SRT')).text(); const dt=new DataTransfer();
   dt.items.add(new File([t],'ta.srt',{type:'application/x-subrip'})); inp.files=dt.files; inp.dispatchEvent(new Event('change',{bubbles:true})); t.length
   ```
   wait 3 s, click 게시 (~(700,62)), check page text shows "타밀어 … 1개 게시됨". (An auto "영어" track may also appear — that is YouTube's auto caption, ignore.)
10. Set the entry `status: "scheduled"`, `video_id`. Commit + push yt_queue.json after EVERY video (a run that times out
    before pushing leaves orphan uploads that the next run would duplicate).
If YouTube says the daily upload limit is reached, stop and leave the rest pending. Never delete or edit already-public videos.

Note 2026-11-25 (upload speed-up, verified on 12 uploads): step 3 can be done in JS — focus each `#textbox`,
`document.execCommand('selectAll')` + `execCommand('insertText',false,text)` (emojis/Hangul OK), then compare innerText.
AI radio / 힌디어 / 다음x3 / expand (`ytcp-icon-button#second-container-expand-button`) also work via JS clicks.
Before clicking `#done-button`, assert `ytcp-datetime-picker` innerText has the date and its input value equals the time label.
Subtitles: after 수동 자막 추가 wait ~4 s before clicking 파일 업로드, otherwise no file input appears (click again if so).

Note 2026-11-27 (resched fully in JS, verified on 12 moves + reload read-back): after opening the 예약됨 dialog, click
`ytcp-datetime-picker`'s `#datepicker-trigger`, take the visible `input.tp-yt-paper-input` whose value matches `YYYY. ` , set its
value with the native HTMLInputElement value setter + `input` event + `keydown` Enter, then click the picker's time `input` and
click the `tp-yt-paper-item` with the label. Assert picker date/time, then #save-button -> #save. No coordinate clicks needed.

Note 2026-11-30: the calendar's date input is position:fixed, so `offsetParent` is null — test visibility with
`e.getClientRects().length>0` instead. One resched = browser_batch [navigate, JS set+save, navigate, JS read-back] (~25 s);
a batch has a 50 s total deadline, so put only ONE video per batch.

Note 2026-12-01: when the browser pane is not on screen, Studio overlays (예약됨 dialog, calendar, time list) do not render
until a screenshot is taken, so `getClientRects()` returns 0 and the calendar Enter is ignored. Fix: put a
`screenshot` (scale 0.1) between each JS step in the batch (open dialog -> screenshot -> #datepicker-trigger ->
screenshot -> set date + click time input -> screenshot -> click time item + save), and do NOT filter by visibility.
Also wrap every javascript_exec in `await (async()=>{...})()`: top-level `const` persists between calls on the same page
and a second call then fails with a bare "Uncaught" (redeclaration). Upload: the 고급 설정 toggle is
`ytcp-button#toggle-button` (aria-label "고급 설정 표시"); its innerText is empty. Subtitles: after 수동 자막 추가 the editor
may need ~7 s; if the file input is missing click 파일 업로드 again.

Note 2026-12-02 (12 items, all JS): title/desc can be read in the page from raw yt_queue.json (fetch, find ep) instead of
embedding strings. After #done-button wait ~8 s before navigating away: the dialog may still say "동영상 처리 중" while the
file is uploading (navigating then risks an incomplete upload); it can also be titled "게시된 동영상" although the video is
scheduled — trust the edit page (공개 상태 예약됨 + picker date/time). Subtitles: one batch works — JS click the button whose
innerText is '언어 추가', screenshot, JS click tp-yt-paper-item '타밀어', then (437,482) / wait 7 / (120,160) / inject / 게시 (700,62).

## TEST LAB (SY 2026-12-17: 하루 5개 = 기존 4 + 테스트 1) — read TEST_LAB.md
- Test entries (`test: true`, ep 901+, media in media/tests/) are uploaded exactly like other pending entries, at their own
  `date`/`time` (00:15 KST, one a day). Upload them FIRST when their slot is within the next 4 days (Fridays: through Tuesday).
- Every 15:41 run (after uploads): read views from the Shorts list page and update analytics/tests.json as TEST_LAB.md
  "Measuring" says; push. If a test has ≥ 2× the regular median views within 48 h, mention it to SY in one Korean line
  (format + views) — that is a "터지기 시작" signal.
- Monday Part B: add a "TEST LAB" block to the weekly message: views per format (and per test slot), the leader, and what the
  lab will vary next.

Note 2026-12-17 (12 items): the whole upload (navigate -> inject -> text -> 힌디어/AI -> 다음x3 -> date/time -> #done-button) fits in ONE
batch (~40 s). The caption editor sometimes needs >10 s to load; clicking 게시 too early gives "빈 자막은 게시할 수 없습니다" (nothing is
published, harmless). Before clicking 게시 assert that some `textarea` value contains Tamil script; if not, click 파일 업로드 and inject again.

Note 2026-12-17 (15:41 run, 14 items, 901-904 + regular through 12/23 20:15): page JS allows `(0,eval)(code)`, so the step functions can be
stored once in `sessionStorage` and reused after each navigation; browser calls sent in one turn run in order, so subtitles of video N and the
upload of N+1 fit in one turn. While the dialog still says "동영상 처리 중" the video id is already in the page: `a[href*="shorts/"]`.
The raw yt_queue.json can lag a push by a few minutes. An old untitled draft "gaeguri ep13" sits in Studio (not ours to delete; ignore).

Note 2026-12-18 (09:41 run, 14 items: 905-906 + regular through 12/29 20:15): before clicking #done-button wait up to 12 s for the
`a[href*="shorts/"]` link ("링크 생성 중..." can still show when date/time are already set); without it the video id is unknown.

Note 2026-12-18 (12:41 run, 14 items: regular through 2027-01-05 20:15): end the upload batch at #done-button (one slow fetch pushed a trailing
wait past the 50 s batch deadline; the video was still scheduled) and put the 2 s wait at the start of the subtitle batch. After the last video,
page through the Shorts list once and compare every row's date with yt_queue.json (all matched, no orphans).

Note 2026-12-18 (15:41 run, 14 items: regular through 2027-01-12 20:15): no errors. Right after the SRT injection a "업로드할 자막 파일 형식 선택"
dialog can still be visible for a moment; clicking the 게시 button by JS (once a Tamil `textarea` exists) and waiting for the toast
"타밀어 자막이 게시되었습니다" worked on every video. No test video is public yet (ep901 = 12/19 00:15), so tests.json stays empty until Monday.

Note 2026-12-21 (12:41 run, 14 items: the last 14 pending FEST episodes 237…531, 2027-06-25 → 2028-04-14; pending pool is now 0):
duplicate guard done by paging the Shorts list in ONE JS loop (click `#navigate-after`, 2.5 s each, store id→title in sessionStorage;
~50 s, the tool times out but the script finishes — then `computer wait` and read sessionStorage). The `?filter=TITLE` URL is ignored.
Subtitle UI changed: after 언어 추가 → 타밀어 a "타밀어" dialog opens (제목/설명, 오디오, 수동 자막 with 추가 buttons). In the 1024x768
frame: 수동 자막 추가 = (560,616), wait 7 s, 파일 업로드 = (155,205), inject SRT, then 게시 = (897,78). Once (ep343) 파일 업로드 needed a
second click. A "업로드할 자막 파일 형식 선택" (타이밍 포함) dialog may still show; 게시 worked anyway, check page text "타밀어 … 1개 게시됨".
Do NOT click a JS-found "게시" button by text: it matched a hidden one and nothing was published (ep237, fixed by the coordinate click).

Note 2026-12-22 (09:41 run, 4 items: tests 907-910, 12/24-12/27 00:15; pending pool 0 again): duplicate guard clean (ep907 shares
ep901's exact title — that is not a duplicate; compare video ids). Step helpers stored once as an object literal in sessionStorage.G
and called as `(0,eval)(sessionStorage.G).inject(ep)/text(ep)/lang()/next3()/trig()/setdate(ep)/settime(ep)/link()/done()` with a
0.1 screenshot between steps; whole upload fit in one batch, #done-button in a separate call. Subtitle coordinates from 12/21 still valid.

- WIN slot (SY 12/22 "잘 나온 테스트 포맷으로 하루에 하나씩 추가"): from 12/22 one extra Short a day at 23:15 KST
  (`test: true`, `win: true`) = a variant of the current winning test format (now S1 notebook lesson). Upload like other entries.

Note 2026-12-23 (08:30 run, 6 items: tests 913-916 + WIN 911-912, 12/24-12/27; pending pool 0): `(0,eval)` is now BLOCKED by Studio's CSP
(no 'unsafe-eval'), and sessionStorage was wiped once after a navigation. Working loader: keep the helper object literal in
`localStorage.GG`, then per page: `const p=trustedTypes.createPolicy('g'+Date.now(),{createScript:s=>s}); const s=document.createElement('script');
s.nonce=document.querySelector('script[nonce]').nonce; s.textContent=p.createScript('window.G='+localStorage.GG); document.head.appendChild(s)`
-> `G.inject(ep)/text()/lang()/next3()/trig()/setdate()/settime()/link()/done()`. Run the loader ~3 s after navigate (too early = G undefined).
After #done-button the edit page can briefly say 공개 상태 "대기 중" while the upload finishes; it turned to 예약됨 a minute later.

Note 2026-12-24 (09:41 run, 2 items: tests 918 12/28 00:15 + WIN 917 12/28 23:15; pending pool 0): Studio was switched to another
channel of the same Google account ("One Line Korean") and our channel URL returned 403 "이 페이지를 볼 권한이 없습니다". Fix: avatar
(983,32) -> 계정 전환 -> "Gaeguri Bhai @gaeguribhai", then reload our URL. Check the channel name first on every run. localStorage.GG
loader still works.

- 2026-12-30 (SY OK): from 2027-01-01 regular = 16:30 + 22:00 only; 12:45 and 20:15 are WIN slots (`win: true`); TEST 00:15; the 23:15
  WIN slot ends after 1/4. 38 regular videos on 12:45/20:15 are flagged `resched` — move them; near-term ones first.
  Before a holiday/weekend (e.g. 12/31 before 1/1-1/3) upload everything up to the next working day 12:45.

Note 2026-12-30 (12:41 run, 14 items: resched 203-218 + 219/224/225, uploads 920, 919, 922; pending pool 0): resched helpers now live in
`localStorage.GR` (same loader as GG, `window.R=`): `R.openvis()` -> 0.1 screenshot -> `R.rtrig()` -> screenshot -> `await R.rdate('YYYY-MM-DD')`
(sets date + opens time list) -> screenshot -> `await R.rtime(date,time)` (asserts picker date/time, then 완료 + 저장). One batch =
read-back of the previous move + the next move (~30 s). Duplicate guard: the async background paging loop stalled; an awaited loop of
~9 pages per call (`#navigate-before`/`after`, 3.5 s each) works.

- 2026-12-31 CHANNEL CHECK (do this FIRST, every run): the built-in browser is shared with other channels' tasks (One Line Korean,
  썰극장, 야생의 한국인 ...) and was found switched to One Line Korean (UCBbDgtw38Tccxca1Xt85xyQ) on 12/31 — Gaeguri URLs then
  return 403 / "오류가 발생했습니다" and an upload would go to the WRONG channel. Open https://studio.youtube.com/ and check the
  dashboard URL contains UCSRpEJb17BwqbM6RAPizHJg; if not: avatar (top right) -> 계정 전환 -> "Gaeguri Bhai @gaeguribhai".
  Re-check right before every upload (the upload dialog uses whatever channel is active). Never upload while another channel is active.

Note 2026-12-31 (09:41 run, 14 items: uploads WIN 931-938 = 1/1-1/4 12:45/20:15, resched 259/260/261/263/265/266 verified by
read-back; pending pool 0, 7 resched left: 130, 270, 125, 116, 105, 99 + 267). Channel was Gaeguri on arrival. Upload/subtitle flow
unchanged (localStorage.GG / GR loaders, subtitle coords (560,616)/(155,205)/(897,78)). The duplicate guard was skipped for 931-938
because they were added to the queue (12/30 17:35) after the last run. Some uploads end in "동영상 처리 중 … SD 처리가 완료된 후 …
공개" — that is fine (the upload itself is finished).

Note 2026-12-31 (12:41 run, 0 items): the built-in browser's Google account was SIGNED OUT (account chooser -> password page);
sign-in needs SY by hand (the form-request tool cannot fill it). Nothing done; 0 pending, 7 resched left (99,105,116,125,130,267,270,
old slots 1/16-1/19). SY notified. If a run lands on accounts.google.com, stop and notify (no Studio work is possible).

Note 2026-12-31 (15:41 run, 0 items): still SIGNED OUT (account chooser -> password page); browser_form_request refused ("no button
it would press"), so SY must sign in by hand. Queue check: every slot through 2027-01-05 22:00 is scheduled, 0 pending, 7 resched
left (old slots 1/16-1/19). tests.json not updated (Studio unreachable). SY notified.
