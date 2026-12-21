import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="공약수 버블 슈터",
    page_icon="🫧",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #f3faff 0%, #fff8e8 100%);
        color: #233b57;
    }
    [data-testid="stHeader"] {
        background: transparent;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🫧 공약수 버블 슈터")

game_html = r"""
<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>
    * { box-sizing: border-box; }
    body {
      margin: 0;
      color: #294361;
      font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background: #f3faff;
    }
    .game {
      position: relative;
      max-width: 980px;
      margin: 0 auto;
      padding: 14px;
      zoom: 0.62;
      border: 1px solid #c5dff5;
      border-radius: 18px;
      background: linear-gradient(150deg, #ffffff, #eaf6ff 75%);
      box-shadow: 0 12px 30px #6994bd26;
    }
    .toolbar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 10px;
    }
    .stats {
      display: grid;
      flex: 1 1 auto;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 8px;
    }
    .stat {
      min-width: 0;
      min-height: 68px;
      padding: 10px 12px;
      border: 1px solid #c9e2f6;
      border-radius: 12px;
      background: #f6fbff;
    }
    .stat-label {
      display: block;
      color: #587491;
      font-size: 14px;
    }
    .stat-value {
      display: block;
      margin-top: 2px;
      color: #25415f;
      font-size: 24px;
      font-weight: 750;
    }
    .stat-description {
      display: block;
      margin-top: 3px;
      color: #587491;
      font-size: 12px;
      line-height: 1.3;
    }
    button {
      flex: 0 0 auto;
      padding: 10px 14px;
      border: 0;
      border-radius: 10px;
      color: #173c56;
      background: #8fe7ce;
      font-size: 14px;
      font-weight: 750;
      cursor: pointer;
    }
    button:hover { background: #b5f2df; }
    .stage-shell { position: relative; }
    .bubble-rules-hint {
      position: absolute;
      top: 8px;
      right: calc(100% + 10px);
      width: 270px;
      padding: 12px 14px;
      border: 1px solid #a9cee9;
      border-radius: 10px;
      background: linear-gradient(145deg, #ffffff, #fff8e8);
      color: #294361;
      box-shadow: 0 5px 16px #26394322;
      font-size: 17px;
      font-weight: 700;
      line-height: 1.55;
    }
    .stage {
      position: relative;
      overflow: hidden;
      border: 1px solid #b8d7f0;
      border-radius: 14px;
      background: #e4f4ff;
    }
    .gcd-bomb-hint {
      position: absolute;
      z-index: 2;
      top: 92%;
      left: calc(100% + 8px);
      width: 220px;
      padding: 9px 11px;
      border: 1px solid #e8a34f;
      border-radius: 8px;
      background: #fff8e9;
      color: #664a38;
      box-shadow: 0 4px 12px #8b3c2733;
      font-size: 15px;
      font-weight: 750;
      line-height: 1.4;
      pointer-events: none;
    }
    canvas {
      display: block;
      width: 100%;
      height: auto;
      touch-action: none;
      cursor: crosshair;
    }
    .message {
      position: absolute;
      top: 44%;
      left: 50%;
      display: none;
      min-width: 210px;
      padding: 18px 22px;
      border: 1px solid #a9cee9;
      border-radius: 16px;
      background: #ffffffed;
      color: #25415f;
      text-align: center;
      transform: translate(-50%, -50%);
      pointer-events: none;
    }
    .message strong { display: block; font-size: 24px; }
    .message span { display: block; margin-top: 5px; color: #587491; }
    .feedback {
      position: absolute;
      top: 66%;
      left: 50%;
      display: none;
      z-index: 15;
      max-width: 88%;
      padding: 16px 24px;
      border: 1px solid #a9cee9;
      border-radius: 12px;
      background: #ffffffed;
      color: #25415f;
      font-weight: 700;
      font-size: 40px;
      line-height: 1.2;
      text-align: center;
      white-space: normal;
      opacity: 0;
      transform: translate(-50%, -8px);
      transition: opacity 180ms ease, transform 180ms ease;
      pointer-events: none;
    }
    .feedback.is-visible {
      opacity: 1;
      transform: translate(-50%, 0);
    }
    .quiz-overlay {
      position: absolute;
      inset: 0;
      z-index: 10;
      display: flex;
      justify-content: center;
      align-items: flex-start;
      padding: 15% 5% 4%;
      background: #19304b88;
      opacity: 0;
      visibility: hidden;
      transition: opacity 180ms ease, visibility 180ms ease;
    }
    .quiz-overlay.is-visible {
      opacity: 1;
      visibility: visible;
    }
    .quiz-scroll {
      width: 92%;
      max-width: 760px;
      max-height: 78%;
      overflow-y: auto;
      border-radius: 18px;
      opacity: 0.3;
      transform: scaleY(0.04);
      transform-origin: top center;
      box-shadow: 0 16px 30px #17263d66;
      transition: transform 500ms cubic-bezier(0.22, 0.8, 0.25, 1), opacity 260ms ease;
    }
    .quiz-overlay.is-open .quiz-scroll {
      opacity: 1;
      transform: scaleY(1);
    }
    .quiz-rod {
      height: 18px;
      border: 1px solid #a97936;
      border-radius: 10px;
      background: linear-gradient(180deg, #ffe9ae, #bd8740 46%, #f5d894 72%, #a66c2d);
      box-shadow: inset 0 2px 3px #fff3cc, 0 2px 4px #60451e66;
    }
    .quiz-paper {
      padding: 16px 22px;
      border-right: 3px solid #d6b66f;
      border-left: 3px solid #d6b66f;
      background:
        radial-gradient(ellipse at 18% 0%, #fffef4aa, transparent 62%),
        repeating-linear-gradient(0deg, #fff4d5, #fff4d5 7px, #f8edcc 8px);
      color: #473b2b;
      text-align: center;
    }
    .quiz-paper h2 {
      margin: 0;
      color: #714d24;
      font-size: 32px;
    }
    .quiz-prompt {
      margin: 4px 0 12px;
      font-size: 20px;
    }
    .quiz-equations {
      display: grid;
      gap: 7px;
      margin: 0;
      padding: 0;
      list-style: none;
    }
    .quiz-equation {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 7px;
      min-height: 48px;
      font-size: 30px;
      font-weight: 750;
      white-space: nowrap;
    }
    .quiz-blank {
      display: inline-flex;
      min-width: 62px;
      min-height: 43px;
      align-items: center;
      justify-content: center;
      padding: 0 8px;
      border: 3px dashed #b48743;
      border-radius: 9px;
      background: #fffdf4;
      color: #246c66;
    }
    .quiz-blank.current {
      border-color: #e27f38;
      animation: quiz-pulse 800ms ease-in-out infinite alternate;
    }
    .quiz-blank.filled {
      border-style: solid;
      border-color: #52966e;
      background: #e1f4df;
    }
    .quiz-answers {
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      gap: 10px;
      margin-top: 12px;
    }
    .quiz-answer-card {
      min-width: 64px;
      min-height: 54px;
      padding: 6px 16px;
      border: 2px solid #bd8740;
      border-radius: 12px;
      background: linear-gradient(145deg, #fffefa, #f3d99e);
      color: #463821;
      font-size: 28px;
      font-weight: 800;
      box-shadow: 0 3px 0 #b88a4e;
      touch-action: manipulation;
      cursor: pointer;
    }
    .quiz-answer-card:hover:not(:disabled) {
      transform: translateY(-2px);
      background: #fff3c9;
    }
    .quiz-answer-card:disabled {
      border-color: #64a77a;
      background: #d7eed9;
      color: #286343;
      box-shadow: none;
      cursor: default;
    }
    .quiz-answer-card.shake { animation: quiz-shake 320ms ease; }
    .quiz-feedback {
      min-height: 1.5em;
      margin: 10px 0 0;
      color: #745328;
      font-size: 20px;
      font-weight: 700;
    }
    .quiz-feedback.is-error { color: #a74637; }
    .quiz-feedback.is-success { color: #28704b; }
    .bomb-feedback {
      top: 24%;
      max-width: 90%;
      border-color: #ffb264;
      background: #fff8e9f2;
      color: #a84624;
      box-shadow: 0 8px 26px #8b3c2744;
    }
    .bomb-feedback strong { display: block; font-size: 46px; }
    .bomb-feedback span {
      display: block;
      margin-top: 5px;
      color: #664a38;
      font-size: 22px;
    }
    .bomb-input-overlay {
      position: absolute;
      inset: 0;
      z-index: 20;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 18px;
      background: #18324c99;
    }
    .bomb-input-overlay.is-open { display: flex; }
    .bomb-input-dialog {
      width: min(440px, 100%);
      padding: 24px;
      border: 2px solid #f6a14e;
      border-radius: 20px;
      background: linear-gradient(145deg, #fffdf6, #ffe9cb);
      box-shadow: 0 14px 36px #17263d66;
      text-align: center;
    }
    .bomb-input-dialog h2 {
      margin: 0 0 8px;
      color: #9a4927;
      font-size: 30px;
    }
    .bomb-input-dialog p { margin: 0 0 14px; font-size: 18px; }
    .bomb-input-dialog input {
      width: 100%;
      min-height: 54px;
      padding: 8px 12px;
      border: 2px solid #d6a35c;
      border-radius: 12px;
      color: #273f54;
      background: #fff;
      font-size: 28px;
      text-align: center;
    }
    .bomb-input-error {
      min-height: 1.4em;
      margin: 8px 0;
      color: #ae342d;
      font-size: 16px;
      font-weight: 700;
    }
    .bomb-input-actions { display: flex; justify-content: center; gap: 10px; }
    .bomb-input-actions button { min-width: 104px; min-height: 46px; font-size: 17px; }
    .bomb-input-actions .cancel-bomb { background: #dce8f1; }
    @keyframes quiz-pulse {
      to { box-shadow: 0 0 0 5px #f4a24a55; }
    }
    @keyframes quiz-shake {
      25% { transform: translateX(-6px); }
      50% { transform: translateX(6px); }
      75% { transform: translateX(-4px); }
    }
    .hint {
      margin: 10px 2px 0;
      color: #587491;
      font-size: 13px;
      line-height: 1.5;
    }
    @media (max-width: 520px) {
      .game { zoom: 1; padding: 8px; border-radius: 12px; }
      .toolbar { align-items: flex-start; flex-wrap: wrap; }
      .stats { flex-basis: 100%; grid-template-columns: repeat(2, minmax(0, 1fr)); }
      .stat { min-height: 64px; padding: 8px 10px; }
      .stat-label { font-size: 13px; }
      .stat-value { font-size: 21px; }
      .stat-description { font-size: 11px; }
      button { padding: 9px 10px; font-size: 12px; }
      .bubble-rules-hint {
        position: static;
        width: min(100%, 520px);
        margin: 0 auto 8px;
        font-size: 15px;
      }
      .feedback { max-width: 94%; padding: 10px 14px; font-size: 26px; }
      .quiz-overlay { padding: 16% 3% 3%; }
      .quiz-scroll { width: 96%; max-height: 80%; }
      .quiz-paper { padding: 10px 12px; }
      .quiz-paper h2 { font-size: 25px; }
      .quiz-prompt { margin: 3px 0 8px; font-size: 16px; }
      .quiz-equations { gap: 4px; }
      .quiz-equation { min-height: 38px; gap: 4px; font-size: 22px; }
      .quiz-blank { min-width: 46px; min-height: 34px; padding: 0 5px; }
      .quiz-answers { gap: 7px; margin-top: 8px; }
      .quiz-answer-card { min-width: 48px; min-height: 44px; padding: 4px 10px; font-size: 22px; }
      .quiz-feedback { margin-top: 7px; font-size: 16px; }
      .gcd-bomb-hint {
        position: static;
        width: min(100%, 360px);
        margin: 8px 2px 0 auto;
        font-size: 13px;
      }
      .bomb-feedback strong { font-size: 34px; }
      .bomb-feedback span { font-size: 17px; }
      .bomb-input-dialog { padding: 18px; }
      .bomb-input-dialog h2 { font-size: 25px; }
      .bomb-input-dialog p { font-size: 16px; }
    }
  </style>
</head>
<body>
  <main class="game">
    <div class="toolbar">
      <div class="stats" aria-live="polite">
        <div class="stat"><span class="stat-label">점수</span><strong class="stat-value" id="score">0</strong></div>
        <div class="stat"><span class="stat-label">남은 버블</span><strong class="stat-value" id="remaining">0</strong></div>
        <div class="stat"><span class="stat-label">슈터 숫자</span><strong class="stat-value" id="shooter">--</strong></div>
        <div class="stat"><span class="stat-label">다음 줄까지</span><strong class="stat-value" id="shots-left">7</strong><span class="stat-description" id="shots-left-description">7 뒤에 한 줄이 추가로 생성됩니다.</span></div>
      </div>
      <button id="restart" type="button">새 게임</button>
    </div>
    <div class="stage-shell">
      <aside class="bubble-rules-hint" role="note">슈터 숫자로 나누어떨어지는 연결 버블이 함께 터져요. 예: 5를 쏘면 15, 25처럼 5의 배수가 대상이에요. 2를 쏘면 최대 2개까지만 터져요.</aside>
      <div class="stage">
      <canvas id="board" width="900" height="900" aria-label="버블 슈터 게임판"></canvas>
      <div class="message" id="message"><strong></strong><span></span></div>
      <div class="feedback" id="feedback" role="status" aria-live="polite"></div>
      <div class="quiz-overlay" id="quiz-overlay" aria-hidden="true">
        <div class="quiz-scroll" role="dialog" aria-modal="true" aria-labelledby="quiz-title">
          <div class="quiz-rod"></div>
          <div class="quiz-paper">
            <h2 id="quiz-title">약수는 곱셈에서 찾을 수 있다!</h2>
            <p class="quiz-prompt">빈칸에 알맞은 수를 위에서부터 차례로 골라 보세요!</p>
            <ol class="quiz-equations" id="quiz-equations"></ol>
            <div class="quiz-answers" id="quiz-answers"></div>
            <p class="quiz-feedback" id="quiz-feedback" role="status" aria-live="polite"></p>
          </div>
          <div class="quiz-rod"></div>
        </div>
      </div>
      <div class="feedback bomb-feedback" id="bomb-feedback" role="status" aria-live="polite">
        <strong></strong><span></span>
      </div>
      <div class="bomb-input-overlay" id="bomb-input-overlay" aria-hidden="true">
        <form class="bomb-input-dialog" id="bomb-input-form" role="dialog" aria-modal="true" aria-labelledby="bomb-input-title" novalidate>
          <h2 id="bomb-input-title">최대공약수 폭탄</h2>
          <p>두 버블의 최대공약수를 예상해 숫자로 입력해 보세요.</p>
          <input id="bomb-input" type="number" inputmode="numeric" step="1" autocomplete="off" aria-label="폭탄 숫자">
          <div class="bomb-input-error" id="bomb-input-error" role="status" aria-live="polite"></div>
          <div class="bomb-input-actions">
            <button type="submit">확인</button>
            <button class="cancel-bomb" id="bomb-input-cancel" type="button">취소</button>
          </div>
        </form>
      </div>
    </div>
      <aside class="gcd-bomb-hint" role="note">최대공약수 버블은 5번의 한 번씩 사용할 수 있습니다!</aside>
    </div>
    <p class="hint">마우스나 손가락으로 조준하고 클릭 또는 탭해 발사하세요. 짝수는 파랑·청록, 홀수는 노랑·주황 계열이에요. 점선은 예상 궤적입니다. 불타는 오른쪽 아래 버블을 눌러 최대공약수를 입력하고, 사용 후 5번 더 쏘면 다시 준비돼요.</p>
  </main>
  <script>
    "use strict";
    const canvas = document.getElementById("board");
    const stageEl = canvas.parentElement;
    const ctx = canvas.getContext("2d");
    const scoreEl = document.getElementById("score");
    const remainingEl = document.getElementById("remaining");
    const shooterEl = document.getElementById("shooter");
    const shotsLeftEl = document.getElementById("shots-left");
    const shotsLeftDescriptionEl = document.getElementById("shots-left-description");
    const messageEl = document.getElementById("message");
    const feedbackEl = document.getElementById("feedback");
    const quizOverlay = document.getElementById("quiz-overlay");
    const quizEquationsEl = document.getElementById("quiz-equations");
    const quizAnswersEl = document.getElementById("quiz-answers");
    const quizFeedbackEl = document.getElementById("quiz-feedback");
    const bombFeedbackEl = document.getElementById("bomb-feedback");
    const bombInputOverlay = document.getElementById("bomb-input-overlay");
    const bombInputForm = document.getElementById("bomb-input-form");
    const bombInput = document.getElementById("bomb-input");
    const bombInputError = document.getElementById("bomb-input-error");
    const bombInputCancel = document.getElementById("bomb-input-cancel");

    const WIDTH = canvas.width;
    const HEIGHT = canvas.height;
    const RADIUS = 32;
    const DIAMETER = RADIUS * 2;
    const COLS = 13;
    const DX = 66;
    const DY = 57;
    const TOP = 48;
    const SHOOTER_X = WIDTH / 2;
    const SHOOTER_Y = 822;
    const GCD_BOMB_RADIUS = 40;
    const GCD_BOMB_X = WIDTH - GCD_BOMB_RADIUS - 20;
    const GCD_BOMB_Y = HEIGHT - GCD_BOMB_RADIUS - 20;
    const GCD_BOMB_COOLDOWN_SHOTS = 5;
    const DANGER_Y = 764;
    const SHOT_INITIAL_SPEED = 190;
    const SHOT_ACCELERATION = 1700;
    const SHOT_MAX_SPEED = 900;
    const BASE_X = (WIDTH - ((COLS - 0.5) * DX + DIAMETER)) / 2 + RADIUS;
    const SHOOTER_VALUES = [2, 4, 5, 6, 8, 9];
    const SHOTS_PER_NEW_ROW = 7;
    const NORMAL_POP_LIMIT = 6;
    const RARE_BIG_POP_LIMIT = 7;
    const RARE_BIG_POP_CHANCE = 0.005;
    const TWO_SHOT_POP_LIMIT = 2;
    const QUIZ_CHANCE = 0.33;
    const QUIZ_INTRO_MS = 1350;
    const QUIZ_CLOSE_MS = 500;
    const POP_STEP_MS = 240;
    const POP_DURATION_MS = 300;
    const DROP_STEP_MS = 90;
    const DROP_DURATION_MS = 650;
    const EXTRA_BUBBLE_VALUES = [54, 56, 63, 64, 72, 60, 70, 80, 81, 90];
    const BUBBLE_VALUES = [
      ...Array.from({length: 41}, (_, index) => index + 10),
      ...EXTRA_BUBBLE_VALUES
    ]
      .filter(value => SHOOTER_VALUES.some(divisor => value % divisor === 0));
    const EVEN_PALETTES = [
      {base: "#ff981f", highlight: "#fff0bf", shadow: "#a34a10"},
      {base: "#ff7900", highlight: "#ffe0ad", shadow: "#983b0c"}
    ];
    const ODD_PALETTES = [
      {base: "#33c96b", highlight: "#d4ffe2", shadow: "#145a34"},
      {base: "#82d93c", highlight: "#e9ffc7", shadow: "#38651c"}
    ];
    const FOUR_MULTIPLE_VALUES = BUBBLE_VALUES.filter(value => value % 4 === 0);
    const NON_FOUR_BUBBLE_VALUES = BUBBLE_VALUES.filter(value => value % 4 !== 0);
    const EVEN_BUBBLE_VALUES = NON_FOUR_BUBBLE_VALUES.filter(value => value % 2 === 0);
    const ODD_BUBBLE_VALUES = NON_FOUR_BUBBLE_VALUES.filter(value => value % 2 === 1);
    const FOUR_CLUSTER_SIZES = [2, 2, 2, 2, 3, 3, 3, 3, 5, 6];
    const FOUR_CLUSTER_COUNT = 10;

    let grid;
    let score;
    let shooterValue;
    let shotCount;
    let flight;
    let aim = {x: SHOOTER_X, y: TOP};
    let state;
    let popAnimation;
    let feedbackTimeout;
    let pendingQuiz = null;
    let activeQuiz = null;
    let quizResumeState = "playing";
    let quizIndex = 0;
    let quizIntroTimer;
    let quizCloseTimer;
    let gcdBombValue = null;
    let gcdBombSelected = false;
    let gcdBombReadyAtShot = 0;
    let bombInputPreviousState = "playing";
    let bombFeedbackTimeout;
    let lastTime = 0;

    function randomItem(items) {
      return items[Math.floor(Math.random() * items.length)];
    }

    function randomBubbleValue(isEven) {
      return randomItem(isEven ? EVEN_BUBBLE_VALUES : ODD_BUBBLE_VALUES);
    }

    function randomShooterFrom(candidates, matchCounts = null) {
      const weights = candidates.map(value =>
        (value === 2 ? 0.05 : value === 4 ? 0.1 : 0.2125)
          * (matchCounts ? Math.sqrt(matchCounts.get(value)) : 1)
      );
      let pick = Math.random() * weights.reduce((sum, weight) => sum + weight, 0);
      for (let index = 0; index < candidates.length; index++) {
        pick -= weights[index];
        if (pick < 0) return candidates[index];
      }
      return candidates[candidates.length - 1];
    }

    function randomShooterValue() {
      const topRow = grid.find(row => row.some(value => value !== null));
      const topValues = topRow ? topRow.filter(value => value !== null) : [];
      if (!topValues.length) return randomShooterFrom(SHOOTER_VALUES);

      const matchCounts = new Map(SHOOTER_VALUES.map(shooter => [
        shooter,
        topValues.filter(value => value % shooter === 0).length
      ]));
      const matching = SHOOTER_VALUES.filter(shooter => matchCounts.get(shooter) > 0);
      const nonMatching = SHOOTER_VALUES.filter(shooter => matchCounts.get(shooter) === 0);
      if (Math.random() < 0.9 && matching.length) {
        return randomShooterFrom(matching, matchCounts);
      }
      if (nonMatching.length) return randomShooterFrom(nonMatching);

      // When all allowed values can pop the top row, prefer the least useful one for the miss chance.
      const fewestMatches = Math.min(...matchCounts.values());
      const leastHelpful = SHOOTER_VALUES.filter(
        shooter => matchCounts.get(shooter) === fewestMatches
      );
      return randomShooterFrom(leastHelpful, matchCounts);
    }

    function paletteForValue(value) {
      if (value % 2 === 0) {
        return EVEN_PALETTES[value % 4 === 0 ? 0 : 1];
      }
      return ODD_PALETTES[value % 5 === 0 ? 1 : 0];
    }

    function newRow() {
      const currentValues = grid.flat().filter(value => value !== null);
      const currentEvenCount = currentValues.filter(value => value % 2 === 0).length;
      const targetEvenCount = Math.round((currentValues.length + COLS) / 2)
        + Math.floor(Math.random() * 5) - 2;
      const evenCount = Math.max(0, Math.min(COLS, targetEvenCount - currentEvenCount));
      const parities = Array.from({length: COLS}, (_, index) => index < evenCount);

      for (let index = parities.length - 1; index > 0; index--) {
        const swapIndex = Math.floor(Math.random() * (index + 1));
        [parities[index], parities[swapIndex]] = [parities[swapIndex], parities[index]];
      }

      return parities.map(randomBubbleValue);
    }

    function newGame() {
      clearTimeout(quizIntroTimer);
      clearTimeout(quizCloseTimer);
      clearTimeout(bombFeedbackTimeout);
      grid = Array.from({length: 7}, () => Array(COLS).fill(null));
      placeFourClusters();
      fillInitialBubblesBalanced();
      score = 0;
      shooterValue = randomShooterValue();
      shotCount = 0;
      flight = null;
      popAnimation = null;
      state = "playing";
      messageEl.style.display = "none";
      feedbackEl.style.display = "none";
      feedbackEl.classList.remove("is-visible");
      quizOverlay.classList.remove("is-visible", "is-open");
      quizOverlay.setAttribute("aria-hidden", "true");
      quizEquationsEl.replaceChildren();
      quizAnswersEl.replaceChildren();
      quizFeedbackEl.textContent = "";
      pendingQuiz = null;
      activeQuiz = null;
      quizIndex = 0;
      quizIntroTimer = null;
      quizCloseTimer = null;
      gcdBombValue = null;
      gcdBombSelected = false;
      gcdBombReadyAtShot = 0;
      bombInputOverlay.classList.remove("is-open");
      bombInputOverlay.setAttribute("aria-hidden", "true");
      bombInput.value = "";
      bombInputError.textContent = "";
      bombFeedbackEl.style.display = "none";
      bombFeedbackEl.classList.remove("is-visible");
      clearTimeout(feedbackTimeout);
      updateStats();
    }

    function fillInitialBubblesBalanced() {
      const emptyCells = [];
      let evenCount = 0;
      for (let row = 0; row < grid.length; row++) {
        for (let col = 0; col < COLS; col++) {
          if (grid[row][col] === null) emptyCells.push([row, col]);
          else if (grid[row][col] % 2 === 0) evenCount++;
        }
      }

      const targetEvenCount = Math.round(grid.length * COLS / 2)
        + Math.floor(Math.random() * 7) - 3;
      const evenToAdd = Math.max(
        0,
        Math.min(emptyCells.length, targetEvenCount - evenCount)
      );
      for (let index = emptyCells.length - 1; index > 0; index--) {
        const swapIndex = Math.floor(Math.random() * (index + 1));
        [emptyCells[index], emptyCells[swapIndex]] = [emptyCells[swapIndex], emptyCells[index]];
      }

      emptyCells.forEach(([row, col], index) => {
        grid[row][col] = randomBubbleValue(index < evenToAdd);
      });
    }

    function cellCenter(row, col) {
      return {
        x: BASE_X + col * DX + (row % 2) * DX / 2,
        y: TOP + row * DY
      };
    }

    function validCell(row, col) {
      return row >= 0 && row < grid.length && col >= 0 && col < COLS;
    }

    function neighbors(row, col) {
      const result = [];
      for (const dc of [-1, 1]) {
        if (validCell(row, col + dc)) result.push([row, col + dc]);
      }
      const offset = row % 2 === 0 ? [-1, 0] : [0, 1];
      for (const dr of [-1, 1]) {
        for (const dc of offset) {
          if (validCell(row + dr, col + dc)) result.push([row + dr, col + dc]);
        }
      }
      return result;
    }

    function placeFourClusters() {
      const fourCells = new Set();
      let clustersPlaced = 0;
      let attempts = 0;

      while (clustersPlaced < FOUR_CLUSTER_COUNT && attempts < 100) {
        attempts++;
        const starts = [];
        for (let row = 0; row < grid.length; row++) {
          for (let col = 0; col < COLS; col++) {
            const key = `${row}:${col}`;
            if (!fourCells.has(key) && !neighbors(row, col).some(([r, c]) =>
              fourCells.has(`${r}:${c}`)
            )) {
              starts.push([row, col]);
            }
          }
        }
        if (!starts.length) break;

        const [startRow, startCol] = randomItem(starts);
        const cluster = new Set([`${startRow}:${startCol}`]);
        const targetSize = randomItem(FOUR_CLUSTER_SIZES);
        while (cluster.size < targetSize) {
          const frontier = new Set();
          for (const key of cluster) {
            const [row, col] = key.split(":").map(Number);
            for (const [nextRow, nextCol] of neighbors(row, col)) {
              const nextKey = `${nextRow}:${nextCol}`;
              if (!fourCells.has(nextKey) && !cluster.has(nextKey)
                  && !neighbors(nextRow, nextCol).some(([r, c]) =>
                    fourCells.has(`${r}:${c}`)
                  )) {
                frontier.add(nextKey);
              }
            }
          }
          if (!frontier.size) break;
          cluster.add(randomItem([...frontier]));
        }

        if (![2, 3, 5, 6].includes(cluster.size)) continue;
        for (const key of cluster) {
          const [row, col] = key.split(":").map(Number);
          fourCells.add(key);
          grid[row][col] = randomItem(FOUR_MULTIPLE_VALUES);
        }
        clustersPlaced++;
      }
    }

    function bubbleMatches(value, divisor) {
      return Number.isInteger(value) && value % divisor === 0;
    }

    function updateStats() {
      scoreEl.textContent = score.toLocaleString();
      const onBoard = grid.flat().filter(value => value !== null).length;
      const animating = popAnimation
        ? popAnimation.items.length - popAnimation.removedCount
        : 0;
      remainingEl.textContent = (onBoard + animating).toString();
      shooterEl.textContent = shooterValue.toString();
      const shotsLeft = SHOTS_PER_NEW_ROW - (shotCount % SHOTS_PER_NEW_ROW);
      shotsLeftEl.textContent = shotsLeft.toString();
      shotsLeftDescriptionEl.textContent = `${shotsLeft} 뒤에 한 줄이 추가로 생성됩니다.`;
    }

    function showMessage(title, detail) {
      messageEl.querySelector("strong").textContent = title;
      messageEl.querySelector("span").textContent = detail;
      messageEl.style.display = "block";
    }

    function showFeedback(text, duration = 3000) {
      feedbackEl.textContent = text;
      feedbackEl.style.removeProperty("left");
      feedbackEl.style.removeProperty("top");
      feedbackEl.style.display = "block";
      feedbackEl.classList.remove("is-visible");
      requestAnimationFrame(() => feedbackEl.classList.add("is-visible"));
      clearTimeout(feedbackTimeout);
      feedbackTimeout = setTimeout(() => {
        feedbackEl.classList.remove("is-visible");
        feedbackTimeout = setTimeout(() => {
          feedbackEl.style.display = "none";
        }, 180);
      }, Math.max(0, duration - 180));
    }

    function showPopSubtitle(text, poppedBubbles, duration = 1350) {
      showFeedback(text, duration);
      if (!poppedBubbles.length) return;

      const minX = Math.min(...poppedBubbles.map(bubble => bubble.x));
      const maxX = Math.max(...poppedBubbles.map(bubble => bubble.x));
      const bottomY = Math.max(...poppedBubbles.map(bubble => bubble.y + RADIUS));
      const scaleX = stageEl.clientWidth / WIDTH;
      const scaleY = stageEl.clientHeight / HEIGHT;
      const margin = 10;
      const feedbackWidth = feedbackEl.offsetWidth;
      const feedbackHeight = feedbackEl.offsetHeight;
      const minLeft = margin + feedbackWidth / 2;
      const maxLeft = Math.max(minLeft, stageEl.clientWidth - margin - feedbackWidth / 2);
      const left = Math.max(minLeft, Math.min((minX + maxX) / 2 * scaleX, maxLeft));
      const maxTop = Math.max(margin, stageEl.clientHeight - feedbackHeight - margin);
      const top = Math.max(margin, Math.min((bottomY + 12) * scaleY, maxTop));
      feedbackEl.style.left = `${left}px`;
      feedbackEl.style.top = `${top}px`;
    }

    function showBombResult(title, detail, duration = 1900) {
      const [titleEl, detailEl] = bombFeedbackEl.children;
      titleEl.textContent = title;
      detailEl.textContent = detail;
      clearTimeout(feedbackTimeout);
      feedbackEl.style.display = "none";
      feedbackEl.classList.remove("is-visible");
      bombFeedbackEl.style.display = "block";
      bombFeedbackEl.classList.remove("is-visible");
      requestAnimationFrame(() => bombFeedbackEl.classList.add("is-visible"));
      clearTimeout(bombFeedbackTimeout);
      bombFeedbackTimeout = setTimeout(() => {
        bombFeedbackEl.classList.remove("is-visible");
        bombFeedbackTimeout = setTimeout(() => {
          bombFeedbackEl.style.display = "none";
        }, 180);
      }, Math.max(0, duration - 180));
    }

    function openBombInput() {
      if (state !== "playing" || flight || shotCount < gcdBombReadyAtShot) return;
      bombInput.value = "";
      bombInputError.textContent = "";
      bombInputOverlay.classList.add("is-open");
      bombInputOverlay.setAttribute("aria-hidden", "false");
      bombInputPreviousState = state;
      state = "bomb-input";
      setTimeout(() => bombInput.focus(), 0);
    }

    function closeBombInput() {
      bombInputOverlay.classList.remove("is-open");
      bombInputOverlay.setAttribute("aria-hidden", "true");
      if (state === "bomb-input") state = bombInputPreviousState;
    }

    bombInputForm.addEventListener("submit", event => {
      event.preventDefault();
      const rawValue = bombInput.value.trim();
      const value = Number(rawValue);
      if (value === 1) {
        bombInputError.textContent = "1은 최대공약수 폭탄으로 쓸 수 없어요!";
        bombInput.focus();
        return;
      }
      if (!rawValue || !Number.isSafeInteger(value) || value < 2) {
        bombInputError.textContent = "2 이상의 자연수를 입력해 주세요.";
        bombInput.focus();
        return;
      }
      gcdBombValue = value;
      gcdBombSelected = true;
      closeBombInput();
    });
    bombInputCancel.addEventListener("click", closeBombInput);

    function startQuiz(quiz) {
      activeQuiz = {
        ...quiz,
        answers: quiz.poppedValues.map(value => value / quiz.shooterValue)
      };
      quizIndex = 0;
      quizResumeState = state;
      state = "quiz";
      showPopSubtitle(quiz.subtitle, quiz.poppedBubbles, QUIZ_INTRO_MS);
      quizIntroTimer = setTimeout(() => {
        if (state !== "quiz" || !activeQuiz) return;
        renderQuiz();
        quizOverlay.setAttribute("aria-hidden", "false");
        quizOverlay.classList.add("is-visible");
        requestAnimationFrame(() => {
          if (state === "quiz" && activeQuiz) quizOverlay.classList.add("is-open");
        });
      }, QUIZ_INTRO_MS + 20);
    }

    function renderQuiz() {
      quizEquationsEl.replaceChildren();
      quizAnswersEl.replaceChildren();
      quizFeedbackEl.className = "quiz-feedback";

      activeQuiz.poppedValues.forEach((value, index) => {
        const equation = document.createElement("li");
        equation.className = "quiz-equation";
        const blank = document.createElement("span");
        blank.className = `quiz-blank${index === 0 ? " current" : ""}`;
        blank.dataset.index = String(index);
        blank.textContent = "□";

        if (index % 2 === 0) {
          equation.append(blank, document.createTextNode(` × ${activeQuiz.shooterValue} = ${value}`));
        } else {
          equation.append(
            document.createTextNode(`${activeQuiz.shooterValue} × `),
            blank,
            document.createTextNode(` = ${value}`)
          );
        }
        quizEquationsEl.append(equation);
      });

      const answerValues = activeQuiz.answers;
      const correctValues = new Set(answerValues);
      const distractors = new Set();
      for (const answer of answerValues) {
        for (const candidate of [answer + 1, answer - 1]) {
          if (candidate > 0 && !correctValues.has(candidate)) distractors.add(candidate);
          if (distractors.size === 2) break;
        }
        if (distractors.size === 2) break;
      }
      let nextDistractor = Math.max(...answerValues) + 1;
      while (distractors.size < 2) {
        if (!correctValues.has(nextDistractor)) distractors.add(nextDistractor);
        nextDistractor++;
      }

      const options = [
        ...answerValues,
        ...distractors
      ];
      for (let index = options.length - 1; index > 0; index--) {
        const swapIndex = Math.floor(Math.random() * (index + 1));
        [options[index], options[swapIndex]] = [options[swapIndex], options[index]];
      }

      options.forEach(value => {
        const card = document.createElement("button");
        card.type = "button";
        card.className = "quiz-answer-card";
        card.dataset.value = String(value);
        card.textContent = String(value);
        card.addEventListener("click", handleQuizAnswer);
        quizAnswersEl.append(card);
      });
      quizFeedbackEl.textContent = "첫 번째 식의 빈칸부터 채워 보세요!";
    }

    function handleQuizAnswer(event) {
      if (!activeQuiz) return;
      const card = event.currentTarget;
      const selectedValue = Number(card.dataset.value);
      const expectedValue = activeQuiz.answers[quizIndex];
      if (selectedValue !== expectedValue) {
        const isLaterAnswer = activeQuiz.answers.some(
          (answer, index) => index > quizIndex && answer === selectedValue
        );
        quizFeedbackEl.className = "quiz-feedback is-error";
        quizFeedbackEl.textContent = isLaterAnswer
          ? `먼저 ${quizIndex + 1}번째 식의 빈칸부터 채워 보세요!`
          : "몫을 다시 계산해 보세요!";
        card.classList.remove("shake");
        void card.offsetWidth;
        card.classList.add("shake");
        return;
      }

      const blank = quizEquationsEl.children[quizIndex].querySelector(".quiz-blank");
      blank.textContent = String(selectedValue);
      blank.classList.remove("current");
      blank.classList.add("filled");
      card.disabled = true;
      quizIndex++;

      if (quizIndex === activeQuiz.answers.length) {
        quizFeedbackEl.className = "quiz-feedback is-success";
        quizFeedbackEl.textContent = "모두 맞혔어요! 잘했어요!";
        quizAnswersEl.querySelectorAll("button").forEach(option => {
          option.disabled = true;
        });
        quizCloseTimer = setTimeout(closeQuiz, 850);
        return;
      }

      quizEquationsEl.children[quizIndex]
        .querySelector(".quiz-blank")
        .classList.add("current");
      quizFeedbackEl.className = "quiz-feedback is-success";
      quizFeedbackEl.textContent = `좋아요! 이제 ${quizIndex + 1}번째 식을 채워 보세요.`;
    }

    function closeQuiz() {
      quizOverlay.classList.remove("is-open");
      quizCloseTimer = setTimeout(() => {
        quizOverlay.classList.remove("is-visible");
        quizOverlay.setAttribute("aria-hidden", "true");
        feedbackEl.classList.remove("is-visible");
        feedbackEl.style.display = "none";
        clearTimeout(feedbackTimeout);
        activeQuiz = null;
        state = quizResumeState;
        quizCloseTimer = null;
        updateStats();
      }, QUIZ_CLOSE_MS);
    }

    function finishIfNeeded() {
      const remaining = grid.flat().filter(value => value !== null).length;
      if (remaining === 0) {
        state = "won";
        showMessage("스테이지 클리어!", "새 게임을 눌러 다시 도전하세요.");
        return true;
      }
      const lowest = grid.reduce((max, row, r) =>
        row.some(value => value !== null) ? Math.max(max, r) : max, -1);
      if (lowest >= 0 && TOP + lowest * DY + RADIUS >= DANGER_Y) {
        state = "lost";
        showMessage("게임 오버", "버블이 위험선에 닿았습니다. 다시 도전해 보세요!");
        return true;
      }
      return false;
    }

    function targetVector(pointerX, pointerY) {
      let dx = pointerX - SHOOTER_X;
      let dy = pointerY - SHOOTER_Y;
      if (dy > -40) dy = -40;
      const length = Math.hypot(dx, dy) || 1;
      return {x: dx / length, y: dy / length};
    }

    function traceTrajectory(vector, includeBubbles) {
      let x = SHOOTER_X;
      let y = SHOOTER_Y - RADIUS - 2;
      let vx = vector.x;
      let vy = vector.y;
      const points = [{x, y}];
      for (let distance = 0; distance < 1800; distance += 4) {
        x += vx * 4;
        y += vy * 4;
        if (x <= RADIUS || x >= WIDTH - RADIUS) {
          x = Math.max(RADIUS, Math.min(WIDTH - RADIUS, x));
          vx *= -1;
          points.push({x, y});
        }
        if (y <= TOP - RADIUS) {
          points.push({x, y: TOP - RADIUS});
          break;
        }
        if (includeBubbles && collidesWithBubble(x, y)) {
          points.push({x, y});
          break;
        }
        if (distance % 20 === 0) points.push({x, y});
      }
      return points;
    }

    function collidesWithBubble(x, y) {
      for (let row = 0; row < grid.length; row++) {
        for (let col = 0; col < COLS; col++) {
          if (grid[row][col] === null) continue;
          const center = cellCenter(row, col);
          if (Math.hypot(center.x - x, center.y - y) <= DIAMETER - 1) return true;
        }
      }
      return false;
    }

    function gcd(a, b) {
      while (b !== 0) {
        const remainder = a % b;
        a = b;
        b = remainder;
      }
      return a;
    }

    function distanceToSegment(point, start, end) {
      const dx = end.x - start.x;
      const dy = end.y - start.y;
      const lengthSquared = dx * dx + dy * dy;
      const projection = lengthSquared === 0
        ? 0
        : Math.max(0, Math.min(1, ((point.x - start.x) * dx + (point.y - start.y) * dy) / lengthSquared));
      return Math.hypot(
        point.x - (start.x + projection * dx),
        point.y - (start.y + projection * dy)
      );
    }

    function distanceToTrajectory(point, path) {
      let minimum = Infinity;
      for (let index = 1; index < path.length; index++) {
        minimum = Math.min(minimum, distanceToSegment(point, path[index - 1], path[index]));
      }
      return minimum;
    }

    function findGcdTargetPair(path, impactPoint) {
      if (impactPoint.y <= TOP - RADIUS) return null;
      let bestPair = null;
      let bestScore = Infinity;
      for (let row = 0; row < grid.length; row++) {
        for (let col = 0; col < COLS; col++) {
          const value = grid[row][col];
          if (value === null) continue;
          const firstCenter = cellCenter(row, col);
          for (const [otherRow, otherCol] of neighbors(row, col)) {
            if (otherRow < row || (otherRow === row && otherCol <= col)) continue;
            const otherValue = grid[otherRow][otherCol];
            if (otherValue === null) continue;
            const divisor = gcd(value, otherValue);
            if (divisor < 2) continue;
            const secondCenter = cellCenter(otherRow, otherCol);
            const midpoint = {
              x: (firstCenter.x + secondCenter.x) / 2,
              y: (firstCenter.y + secondCenter.y) / 2
            };
            const lineDistance = distanceToTrajectory(midpoint, path);
            const impactDistance = Math.hypot(
              midpoint.x - impactPoint.x,
              midpoint.y - impactPoint.y
            );
            if (lineDistance > RADIUS * 0.65 || impactDistance > RADIUS * 2.5) continue;
            const score = lineDistance + impactDistance * 0.35;
            if (score >= bestScore) continue;
            bestScore = score;
            bestPair = {
              a: {row, col, value, ...firstCenter},
              b: {row: otherRow, col: otherCol, value: otherValue, ...secondCenter},
              midpoint,
              divisor
            };
          }
        }
      }
      return bestPair;
    }

    function drawGcdPairHighlight(pair, time) {
      if (!pair) return;
      const pulse = 0.82 + Math.sin(time / 100) * 0.12;
      ctx.save();
      ctx.strokeStyle = "#ff552e";
      ctx.lineWidth = 4;
      ctx.shadowColor = "#ff6d36";
      ctx.shadowBlur = 18 * pulse;
      for (const bubble of [pair.a, pair.b]) {
        ctx.beginPath();
        ctx.arc(bubble.x, bubble.y, RADIUS + 5, 0, Math.PI * 2);
        ctx.stroke();
      }
      ctx.restore();
    }

    function fire() {
      if (state !== "playing" || flight) return;
      const vector = targetVector(aim.x, aim.y);
      let targetPair = null;
      let value = shooterValue;
      let kind = "normal";
      if (gcdBombSelected && gcdBombValue !== null) {
        const path = traceTrajectory(vector, false);
        const impactPath = traceTrajectory(vector, true);
        targetPair = findGcdTargetPair(path, impactPath[impactPath.length - 1]);
        if (!targetPair) {
          showFeedback("서로 붙어 있는 두 버블 사이를 조준해 보세요!", 1400);
          return;
        }
        value = gcdBombValue;
        kind = "gcd";
        gcdBombValue = null;
        gcdBombSelected = false;
        gcdBombReadyAtShot = shotCount + GCD_BOMB_COOLDOWN_SHOTS + 1;
      }
      flight = {
        x: SHOOTER_X,
        y: SHOOTER_Y - RADIUS - 2,
        directionX: vector.x,
        directionY: vector.y,
        speed: SHOT_INITIAL_SPEED,
        lastUpdate: performance.now(),
        value,
        kind,
        targetPair
      };
    }

    function nearestEmptyCell(x, y) {
      const approximateRow = Math.max(0, Math.round((y - TOP) / DY));
      let best = null;
      for (let row = Math.max(0, approximateRow - 2); row <= approximateRow + 2; row++) {
        for (let col = 0; col < COLS; col++) {
          if (!grid[row]) grid[row] = Array(COLS).fill(null);
          if (grid[row][col] !== null) continue;
          const center = cellCenter(row, col);
          const distance = Math.hypot(center.x - x, center.y - y);
          if (!best || distance < best.distance) best = {row, col, distance};
        }
      }
      return best;
    }

    function connectedMatches(row, col, divisor) {
      const seeds = [[row, col], ...neighbors(row, col)]
        .filter(([r, c]) => bubbleMatches(grid[r][c], divisor));
      const found = new Set();
      const queue = [...seeds];
      while (queue.length) {
        const [r, c] = queue.pop();
        const key = `${r}:${c}`;
        if (found.has(key) || !bubbleMatches(grid[r][c], divisor)) continue;
        found.add(key);
        for (const [nr, nc] of neighbors(r, c)) {
          if (bubbleMatches(grid[nr][nc], divisor) && !found.has(`${nr}:${nc}`)) {
            queue.push([nr, nc]);
          }
        }
      }
      const matches = [...found].map(key => key.split(":").map(Number));
      if (divisor === 2) return matches.slice(0, TWO_SHOT_POP_LIMIT);
      if (matches.length <= NORMAL_POP_LIMIT) return matches;
      const popLimit = Math.random() < RARE_BIG_POP_CHANCE
        ? RARE_BIG_POP_LIMIT
        : NORMAL_POP_LIMIT;
      return matches.slice(0, popLimit);
    }

    function removeFloatingBubbles() {
      const attached = new Set();
      const queue = [];
      grid.forEach((row, r) => {
        row.forEach((value, c) => {
          if (r === 0 && value !== null) {
            attached.add(`${r}:${c}`);
            queue.push([r, c]);
          }
        });
      });
      while (queue.length) {
        const [row, col] = queue.shift();
        for (const [nr, nc] of neighbors(row, col)) {
          const key = `${nr}:${nc}`;
          if (grid[nr][nc] !== null && !attached.has(key)) {
            attached.add(key);
            queue.push([nr, nc]);
          }
        }
      }
      const dropped = [];
      grid.forEach((row, r) => {
        row.forEach((value, c) => {
          if (value !== null && !attached.has(`${r}:${c}`)) {
            const center = cellCenter(r, c);
            dropped.push({row: r, col: c, value, x: center.x, y: center.y, kind: "drop"});
          }
        });
      });
      return dropped;
    }

    function finishResolvedShot() {
      const quiz = pendingQuiz;
      pendingQuiz = null;
      popAnimation = null;
      state = "playing";
      if (!finishIfNeeded() && shotCount % SHOTS_PER_NEW_ROW === 0) {
        grid.unshift(newRow());
        finishIfNeeded();
      }
      if (state === "playing") shooterValue = randomShooterValue();
      updateStats();
      if (quiz) startQuiz(quiz);
    }

    function bombBlastCells(pair) {
      const candidates = new Map();
      for (const bubble of [pair.a, pair.b]) {
        candidates.set(`${bubble.row}:${bubble.col}`, [bubble.row, bubble.col]);
        for (const [row, col] of neighbors(bubble.row, bubble.col)) {
          candidates.set(`${row}:${col}`, [row, col]);
        }
      }
      return [...candidates.values()].filter(([row, col]) => grid[row][col] !== null);
    }

    function addBombPenaltyBubbles(pair, count) {
      const localCells = new Map();
      const addCell = (row, col) => {
        const key = `${row}:${col}`;
        if (grid[row]?.[col] === null) localCells.set(key, [row, col]);
      };
      for (const bubble of [pair.a, pair.b]) {
        for (const [row, col] of neighbors(bubble.row, bubble.col)) {
          addCell(row, col);
          for (const [nextRow, nextCol] of neighbors(row, col)) {
            addCell(nextRow, nextCol);
          }
        }
      }
      const allEmptyCells = [];
      grid.forEach((row, rowIndex) => {
        row.forEach((value, colIndex) => {
          if (value === null) allEmptyCells.push([rowIndex, colIndex]);
        });
      });
      const candidates = new Map(localCells);
      for (const [row, col] of allEmptyCells) {
        const key = `${row}:${col}`;
        if (!candidates.has(key)) candidates.set(key, [row, col]);
      }
      const orderedCells = [...candidates.values()].sort((first, second) => {
        const firstCenter = cellCenter(first[0], first[1]);
        const secondCenter = cellCenter(second[0], second[1]);
        return Math.hypot(
          firstCenter.x - pair.midpoint.x,
          firstCenter.y - pair.midpoint.y
        ) - Math.hypot(
          secondCenter.x - pair.midpoint.x,
          secondCenter.y - pair.midpoint.y
        );
      });
      const added = orderedCells.slice(0, count);
      for (const [row, col] of added) {
        grid[row][col] = randomItem(BUBBLE_VALUES);
      }
      return added.length;
    }

    function resolveGcdBomb(x, y, value, pair) {
      const pairStillExists = pair
        && grid[pair.a.row]?.[pair.a.col] === pair.a.value
        && grid[pair.b.row]?.[pair.b.col] === pair.b.value;
      if (!pairStillExists) {
        flight = null;
        gcdBombValue = value;
        gcdBombSelected = true;
        gcdBombReadyAtShot = shotCount;
        state = "playing";
        showFeedback("두 버블 사이를 다시 조준해 보세요!", 1400);
        return;
      }

      pendingQuiz = null;
      flight = null;
      shotCount++;
      gcdBombReadyAtShot = shotCount + GCD_BOMB_COOLDOWN_SHOTS;
      if (value === pair.divisor) {
        const matches = bombBlastCells(pair);
        const popping = matches.map(([row, col]) => {
          const center = cellCenter(row, col);
          return {
            row,
            col,
            value: grid[row][col],
            x: center.x,
            y: center.y,
            kind: "pop"
          };
        });
        for (const [row, col] of matches) grid[row][col] = null;
        const dropped = removeFloatingBubbles();
        for (const item of dropped) grid[item.row][item.col] = null;
        score += matches.length * 20 + dropped.length * 25 + 100;
        popAnimation = {
          items: popping.concat(dropped).map((item, index) => ({...item, index})),
          startTime: performance.now(),
          removedCount: 0
        };
        showBombResult("야호~! 최대공약수를 찾았다.", "");
      } else {
        addBombPenaltyBubbles(pair, 2 + Math.floor(Math.random() * 2));
        popAnimation = {
          items: [{x, y, value, kind: "pop", index: 0}],
          startTime: performance.now(),
          removedCount: 0
        };
        showBombResult("이런...", `(${pair.a.value}와 ${pair.b.value}의 최대공약수는 ${pair.divisor}예요)`);
      }
      state = "animating";
      updateStats();
    }

    function updatePopAnimation(time) {
      if (!popAnimation) return;
      const elapsed = time - popAnimation.startTime;
      const removedCount = popAnimation.items.filter(item =>
        elapsed >= item.index * (item.kind === "drop" ? DROP_STEP_MS : POP_STEP_MS)
          + (item.kind === "drop" ? DROP_DURATION_MS : POP_DURATION_MS)
      ).length;
      if (removedCount !== popAnimation.removedCount) {
        popAnimation.removedCount = removedCount;
        updateStats();
      }
      const totalDuration = popAnimation.items.reduce((duration, item) =>
        Math.max(
          duration,
          item.index * (item.kind === "drop" ? DROP_STEP_MS : POP_STEP_MS)
            + (item.kind === "drop" ? DROP_DURATION_MS : POP_DURATION_MS)
        ), 0);
      if (elapsed >= totalDuration) finishResolvedShot();
    }

    function settleShot(x, y, value) {
      pendingQuiz = null;
      if (flight && flight.kind === "gcd") {
        resolveGcdBomb(x, y, value, flight.targetPair);
        return;
      }
      const hit = nearestEmptyCell(x, y);
      if (!hit || TOP + hit.row * DY + RADIUS >= DANGER_Y) {
        flight = null;
        state = "lost";
        showMessage("게임 오버", "버블이 위험선에 닿았습니다. 다시 도전해 보세요!");
        updateStats();
        return;
      }
      const matches = connectedMatches(hit.row, hit.col, value);
      if (matches.length) {
        const popping = matches.map(([row, col]) => {
          const center = cellCenter(row, col);
          return {row, col, value: grid[row][col], x: center.x, y: center.y, kind: "pop"};
        });
        const poppedValues = popping.map(item => item.value);
        const subtitleValues = [...new Set(poppedValues)];
        const subtitle = `${value}는 ${subtitleValues.join(", ")}의 약수입니다.`;
        if (poppedValues.length >= 2 && Math.random() < QUIZ_CHANCE) {
          pendingQuiz = {
            shooterValue: value,
            poppedValues,
            poppedBubbles: popping.map(({x, y}) => ({x, y})),
            subtitle
          };
        } else {
          showPopSubtitle(subtitle, popping, 1350);
        }
        for (const [row, col] of matches) grid[row][col] = null;
        const dropped = removeFloatingBubbles();
        for (const item of dropped) grid[item.row][item.col] = null;
        score += matches.length * 10 + dropped.length * 25;
        shotCount++;
        flight = null;
        popAnimation = {
          items: popping.concat(dropped).map((item, index) => ({...item, index})),
          startTime: performance.now(),
          removedCount: 0
        };
        state = "animating";
        updateStats();
        return;
      } else {
        grid[hit.row][hit.col] = value;
        showFeedback("나누어떨어지지 않아요");
      }
      shotCount++;
      flight = null;
      finishResolvedShot();
    }

    function advanceShot(time) {
      if (!flight) return;
      const elapsed = Math.min((time - flight.lastUpdate) / 1000, 0.05);
      flight.lastUpdate = time;
      flight.speed = Math.min(
        flight.speed + SHOT_ACCELERATION * elapsed,
        SHOT_MAX_SPEED
      );
      const distance = flight.speed * elapsed;
      const steps = Math.max(1, Math.ceil(distance / 7));
      for (let step = 0; step < steps; step++) {
        flight.x += flight.directionX * distance / steps;
        flight.y += flight.directionY * distance / steps;
        if (flight.x <= RADIUS || flight.x >= WIDTH - RADIUS) {
          flight.x = Math.max(RADIUS, Math.min(WIDTH - RADIUS, flight.x));
          flight.directionX *= -1;
        }
        if (flight.y <= TOP - RADIUS || collidesWithBubble(flight.x, flight.y)) {
          settleShot(flight.x, flight.y, flight.value);
          return;
        }
      }
    }

    function drawBubble(x, y, value, scale = 1, alpha = 1) {
      ctx.save();
      ctx.globalAlpha *= alpha;
      ctx.translate(x, y);
      ctx.scale(scale, scale);
      const palette = paletteForValue(value);
      ctx.save();
      ctx.shadowColor = "rgba(0, 0, 0, 0.35)";
      ctx.shadowBlur = 6;
      ctx.shadowOffsetY = 3;
      ctx.beginPath();
      ctx.arc(0, 0, RADIUS, 0, Math.PI * 2);
      ctx.fillStyle = "#2b333a";
      ctx.fill();
      ctx.restore();

      const gradient = ctx.createRadialGradient(
        -RADIUS * 0.35,
        -RADIUS * 0.38,
        1,
        RADIUS * 0.12,
        RADIUS * 0.14,
        RADIUS * 1.2
      );
      gradient.addColorStop(0, palette.highlight);
      gradient.addColorStop(0.28, palette.base);
      gradient.addColorStop(0.68, palette.base);
      gradient.addColorStop(1, palette.shadow);
      ctx.beginPath();
      ctx.arc(0, 0, RADIUS, 0, Math.PI * 2);
      ctx.fillStyle = gradient;
      ctx.fill();

      const coloredHighlight = ctx.createRadialGradient(
        -RADIUS * 0.35,
        -RADIUS * 0.35,
        0,
        -RADIUS * 0.35,
        -RADIUS * 0.35,
        RADIUS * 0.35
      );
      coloredHighlight.addColorStop(0, palette.highlight);
      coloredHighlight.addColorStop(0.4, palette.base);
      coloredHighlight.addColorStop(1, "rgba(255, 255, 255, 0)");
      ctx.beginPath();
      ctx.arc(0, 0, RADIUS, 0, Math.PI * 2);
      ctx.save();
      ctx.globalAlpha *= 0.22;
      ctx.fillStyle = coloredHighlight;
      ctx.fill();
      ctx.restore();

      ctx.save();
      ctx.globalCompositeOperation = "screen";
      ctx.globalAlpha *= 0.3;
      ctx.lineWidth = 1.5;
      ctx.shadowBlur = 5;
      ctx.beginPath();
      ctx.arc(0, 0, RADIUS - 1.5, Math.PI * 0.52, Math.PI * 1.48);
      ctx.strokeStyle = palette.base;
      ctx.shadowColor = palette.base;
      ctx.stroke();
      ctx.beginPath();
      ctx.arc(0, 0, RADIUS + 0.3, -Math.PI * 0.48, Math.PI * 0.05);
      ctx.strokeStyle = palette.highlight;
      ctx.shadowColor = palette.highlight;
      ctx.stroke();
      ctx.beginPath();
      ctx.arc(0, 0, RADIUS - 0.5, -Math.PI * 0.3, Math.PI * 0.28);
      ctx.strokeStyle = palette.base;
      ctx.shadowColor = palette.base;
      ctx.stroke();
      ctx.restore();

      ctx.beginPath();
      ctx.arc(0, 0, RADIUS - 0.5, 0, Math.PI * 2);
      ctx.lineWidth = 1.2;
      ctx.strokeStyle = "rgba(30, 45, 55, 0.6)";
      ctx.stroke();

      ctx.fillStyle = "#FFFFFF";
      const fontSize = value >= 100 ? 14 : value >= 10 ? 18 : 21;
      ctx.font = `bold ${fontSize}px sans-serif`;
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.shadowColor = "rgba(10, 15, 20, 0.65)";
      ctx.shadowBlur = 4;
      ctx.shadowOffsetY = 2;
      ctx.fillText(value, 0, 0);
      ctx.restore();
    }

    function drawGcdFlameAura(x, y, time, radius) {
      const pulse = 0.8 + Math.sin(time / 95) * 0.2;
      ctx.save();
      ctx.translate(x, y);
      ctx.shadowColor = "#ff572f";
      ctx.shadowBlur = 18 * pulse;
      for (let flame = 0; flame < 7; flame++) {
        const angle = flame * Math.PI * 2 / 7 - Math.PI / 2;
        const flicker = 4 + ((Math.sin(time / 80 + flame * 3) + 1) * 4);
        const inner = radius - 3;
        const outer = radius + flicker;
        ctx.beginPath();
        ctx.moveTo(Math.cos(angle - 0.22) * inner, Math.sin(angle - 0.22) * inner);
        ctx.lineTo(Math.cos(angle) * outer, Math.sin(angle) * outer);
        ctx.lineTo(Math.cos(angle + 0.22) * inner, Math.sin(angle + 0.22) * inner);
        ctx.closePath();
        ctx.fillStyle = flame % 2 ? "#ff632e" : "#ffb52e";
        ctx.fill();
      }
      ctx.restore();
    }

    function drawGcdBomb(time) {
      const remaining = Math.max(0, gcdBombReadyAtShot - shotCount);
      const available = remaining === 0;
      const radius = GCD_BOMB_RADIUS;
      if (available) drawGcdFlameAura(GCD_BOMB_X, GCD_BOMB_Y, time, radius);
      ctx.save();
      ctx.translate(GCD_BOMB_X, GCD_BOMB_Y);

      const fill = ctx.createRadialGradient(-8, -9, 2, 2, 4, radius + 3);
      if (available) {
        fill.addColorStop(0, "#fff6c9");
        fill.addColorStop(0.52, "#ffad45");
        fill.addColorStop(1, "#e9482d");
      } else {
        fill.addColorStop(0, "#a9b0b8");
        fill.addColorStop(1, "#4e5965");
      }
      ctx.beginPath();
      ctx.arc(0, 0, radius, 0, Math.PI * 2);
      ctx.fillStyle = fill;
      ctx.fill();
      ctx.lineWidth = 2;
      ctx.strokeStyle = available ? "#fff0b0" : "#c0c6cc";
      ctx.stroke();

      if (gcdBombValue !== null) {
        ctx.fillStyle = "#542a1c";
        ctx.font = `800 ${Math.round(radius * 0.73)}px system-ui, sans-serif`;
        ctx.textAlign = "center";
        ctx.textBaseline = "middle";
        ctx.fillText(gcdBombValue, 0, 1);
      } else if (!available) {
        ctx.fillStyle = "#ffffff";
        ctx.font = `800 ${Math.round(radius * 0.77)}px system-ui, sans-serif`;
        ctx.textAlign = "center";
        ctx.textBaseline = "middle";
        ctx.fillText(Math.min(remaining, GCD_BOMB_COOLDOWN_SHOTS), 0, 1);
      } else {
        ctx.beginPath();
        ctx.arc(0, 0, Math.max(6, radius * 0.23), 0, Math.PI * 2);
        ctx.fillStyle = "#fffbe9";
        ctx.fill();
      }

      if (!available) {
        const progress = Math.max(
          0,
          Math.min(1, 1 - remaining / GCD_BOMB_COOLDOWN_SHOTS)
        );
        ctx.beginPath();
        ctx.arc(0, 0, radius + 5, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * progress);
        ctx.strokeStyle = "#54d2bb";
        ctx.lineWidth = 4;
        ctx.stroke();
      } else if (gcdBombSelected) {
        ctx.beginPath();
        ctx.arc(0, 0, radius + 5, 0, Math.PI * 2);
        ctx.strokeStyle = "#ffe080";
        ctx.lineWidth = 4;
        ctx.stroke();
      }

      ctx.shadowBlur = 0;
      ctx.fillStyle = "#294361";
      ctx.font = "700 12px system-ui, sans-serif";
      ctx.textAlign = "center";
      ctx.textBaseline = "bottom";
      ctx.fillText(
        gcdBombValue !== null && !gcdBombSelected ? "폭탄 선택" : "최대공약수",
        0,
        -radius - 7
      );
      ctx.restore();
    }

    function drawLoadedGcdBubble(x, y, value, time) {
      drawGcdFlameAura(x, y, time, RADIUS);
      ctx.save();
      ctx.translate(x, y);
      const gradient = ctx.createRadialGradient(
        -RADIUS * 0.42,
        -RADIUS * 0.48,
        1,
        RADIUS * 0.16,
        RADIUS * 0.2,
        RADIUS * 1.25
      );
      gradient.addColorStop(0, "#fff5c8");
      gradient.addColorStop(0.28, "#ffc45b");
      gradient.addColorStop(0.68, "#f36a35");
      gradient.addColorStop(1, "#9d2925");
      ctx.beginPath();
      ctx.arc(0, 0, RADIUS, 0, Math.PI * 2);
      ctx.fillStyle = gradient;
      ctx.fill();
      ctx.shadowColor = "#ff672f";
      ctx.shadowBlur = 14;
      ctx.beginPath();
      ctx.arc(0, 0, RADIUS - 1, 0, Math.PI * 2);
      ctx.strokeStyle = "#fff1bd";
      ctx.lineWidth = 2;
      ctx.stroke();
      ctx.fillStyle = "#fff4d4";
      ctx.font = `800 ${value >= 100 ? 14 : value >= 10 ? 18 : 21}px system-ui, sans-serif`;
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.shadowColor = "rgba(70, 18, 12, 0.85)";
      ctx.shadowBlur = 3;
      ctx.shadowOffsetY = 1;
      ctx.fillText(value, 0, 1);
      ctx.restore();
    }

    function drawPopEffect(item, progress) {
      ctx.save();
      ctx.globalAlpha = 1 - progress;
      ctx.strokeStyle = paletteForValue(item.value).base;
      ctx.fillStyle = "#d5d8dc";
      ctx.lineWidth = 1.5 * (1 - progress) + 0.5;
      for (let particle = 0; particle < 12; particle++) {
        const angle = particle * Math.PI / 6;
        const distance = progress * (particle % 2 === 0 ? 38 : 30);
        const gravity = progress * progress * 7;
        const x = item.x + Math.cos(angle) * distance;
        const y = item.y + Math.sin(angle) * distance + gravity;
        const tail = 5 * (1 - progress);
        ctx.beginPath();
        ctx.moveTo(x - Math.cos(angle) * tail, y - Math.sin(angle) * tail);
        ctx.lineTo(x, y);
        ctx.stroke();
        ctx.beginPath();
        ctx.arc(x, y, 2.5 * (1 - progress) + 0.5, 0, Math.PI * 2);
        ctx.fill();
      }
      ctx.restore();
    }

    function drawPopAnimation(time) {
      if (!popAnimation) return;
      popAnimation.items.forEach((item, index) => {
        const delay = item.index * (item.kind === "drop" ? DROP_STEP_MS : POP_STEP_MS);
        const duration = item.kind === "drop" ? DROP_DURATION_MS : POP_DURATION_MS;
        const elapsed = time - popAnimation.startTime - delay;
        if (elapsed < 0) {
          drawBubble(item.x, item.y, item.value);
        } else if (item.kind === "drop") {
          if (elapsed < duration) {
            const progress = elapsed / duration;
            const fallY = item.y + progress * (HEIGHT + RADIUS - item.y);
            drawBubble(item.x + Math.sin(progress * Math.PI * 2) * 5, fallY, item.value);
          }
        } else if (elapsed < duration) {
          drawPopEffect(item, elapsed / duration);
        }
      });
    }

    function draw() {
      const time = performance.now();
      ctx.clearRect(0, 0, WIDTH, HEIGHT);
      const background = ctx.createLinearGradient(0, 0, 0, HEIGHT);
      background.addColorStop(0, "#dff4ff");
      background.addColorStop(1, "#fff5dc");
      ctx.fillStyle = background;
      ctx.fillRect(0, 0, WIDTH, HEIGHT);

      for (let row = 0; row < grid.length; row++) {
        for (let col = 0; col < COLS; col++) {
          const value = grid[row][col];
          if (value === null) continue;
          const center = cellCenter(row, col);
          drawBubble(center.x, center.y, value);
        }
      }

      drawPopAnimation(time);

      ctx.save();
      ctx.setLineDash([9, 8]);
      ctx.lineWidth = 2;
      ctx.strokeStyle = "#f0785d";
      ctx.beginPath();
      ctx.moveTo(0, DANGER_Y);
      ctx.lineTo(WIDTH, DANGER_Y);
      ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = "#b84d39";
      ctx.font = "600 12px system-ui, sans-serif";
      ctx.textAlign = "right";
      ctx.fillText("위험선", WIDTH - 12, DANGER_Y - 8);
      ctx.restore();

      if (state === "playing" && !flight) {
        const vector = targetVector(aim.x, aim.y);
        const path = traceTrajectory(vector, true);
        ctx.save();
        ctx.beginPath();
        path.forEach((point, index) => {
          if (index === 0) ctx.moveTo(point.x, point.y);
          else ctx.lineTo(point.x, point.y);
        });
        ctx.setLineDash([7, 7]);
        ctx.lineWidth = 2;
        ctx.strokeStyle = "#268d83";
        ctx.stroke();
        ctx.restore();
        if (gcdBombSelected) {
          const openPath = traceTrajectory(vector, false);
          const pair = findGcdTargetPair(openPath, path[path.length - 1]);
          drawGcdPairHighlight(pair, time);
        }
      }

      ctx.beginPath();
      ctx.arc(SHOOTER_X, SHOOTER_Y, 27, Math.PI, 0);
      ctx.fillStyle = "#83bce8";
      ctx.fill();
      ctx.beginPath();
      ctx.moveTo(SHOOTER_X - 30, SHOOTER_Y);
      ctx.lineTo(SHOOTER_X + 30, SHOOTER_Y);
      ctx.strokeStyle = "#4d7da7";
      ctx.lineWidth = 3;
      ctx.stroke();
      if (flight?.kind === "gcd") {
        drawLoadedGcdBubble(flight.x, flight.y, flight.value, time);
      } else if (flight) {
        drawBubble(flight.x, flight.y, flight.value);
      } else if (gcdBombSelected && gcdBombValue !== null) {
        drawLoadedGcdBubble(SHOOTER_X, SHOOTER_Y - 1, gcdBombValue, time);
      } else {
        drawBubble(SHOOTER_X, SHOOTER_Y - 1, shooterValue);
      }
      drawGcdBomb(time);

      if (state === "playing") advanceShot(time);
      else if (state === "animating") updatePopAnimation(time);
    }

    function pointerPosition(event) {
      const rect = canvas.getBoundingClientRect();
      return {
        x: (event.clientX - rect.left) * WIDTH / rect.width,
        y: (event.clientY - rect.top) * HEIGHT / rect.height
      };
    }

    canvas.addEventListener("pointermove", event => {
      aim = pointerPosition(event);
    });
    canvas.addEventListener("pointerdown", event => {
      event.preventDefault();
      const pointer = pointerPosition(event);
      aim = pointer;
      if (state !== "playing" || flight) return;
      if (Math.hypot(pointer.x - GCD_BOMB_X, pointer.y - GCD_BOMB_Y) <= GCD_BOMB_RADIUS + 8) {
        if (gcdBombValue !== null) {
          gcdBombSelected = !gcdBombSelected;
          showFeedback(
            gcdBombSelected ? "폭탄 버블을 선택했어요!" : "일반 슈팅 버블을 선택했어요.",
            1200
          );
        } else if (shotCount >= gcdBombReadyAtShot) {
          openBombInput();
        }
        return;
      }
      fire();
    });
    document.getElementById("restart").addEventListener("click", newGame);

    function animate(time) {
      if (time - lastTime >= 16) {
        draw();
        lastTime = time;
      }
      requestAnimationFrame(animate);
    }

    newGame();
    requestAnimationFrame(animate);
  </script>
</body>
</html>
"""

components.html(game_html, height=660, scrolling=False)
