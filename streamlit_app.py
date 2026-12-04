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
st.caption(
    "숫자가 적힌 버블을 조준해 발사하세요. 슈터 숫자의 약수인 버블이 "
    "연결되어 있으면 함께 터집니다."
)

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
      max-width: 980px;
      margin: 0 auto;
      padding: 14px;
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
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }
    .stat {
      min-width: 88px;
      padding: 8px 12px;
      border: 1px solid #c9e2f6;
      border-radius: 12px;
      background: #f6fbff;
    }
    .stat-label {
      display: block;
      color: #587491;
      font-size: 11px;
    }
    .stat-value {
      display: block;
      margin-top: 2px;
      color: #25415f;
      font-size: 18px;
      font-weight: 750;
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
    .stage {
      position: relative;
      overflow: hidden;
      border: 1px solid #b8d7f0;
      border-radius: 14px;
      background: #e4f4ff;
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
    .hint {
      margin: 10px 2px 0;
      color: #587491;
      font-size: 13px;
      line-height: 1.5;
    }
    @media (max-width: 520px) {
      .game { padding: 8px; border-radius: 12px; }
      .toolbar { align-items: flex-start; }
      .stat { min-width: 76px; padding: 7px 9px; }
      .stat-value { font-size: 16px; }
      button { padding: 9px 10px; font-size: 12px; }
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
        <div class="stat"><span class="stat-label">다음 줄까지</span><strong class="stat-value" id="shots-left">5</strong></div>
      </div>
      <button id="restart" type="button">새 게임</button>
    </div>
    <div class="stage">
      <canvas id="board" width="900" height="700" aria-label="버블 슈터 게임판"></canvas>
      <div class="message" id="message"><strong></strong><span></span></div>
    </div>
    <p class="hint">마우스나 손가락으로 조준하고 클릭 또는 탭해 발사하세요. 점선은 벽 반사를 포함한 예상 궤적입니다.</p>
  </main>
  <script>
    "use strict";
    const canvas = document.getElementById("board");
    const ctx = canvas.getContext("2d");
    const scoreEl = document.getElementById("score");
    const remainingEl = document.getElementById("remaining");
    const shooterEl = document.getElementById("shooter");
    const shotsLeftEl = document.getElementById("shots-left");
    const messageEl = document.getElementById("message");

    const WIDTH = canvas.width;
    const HEIGHT = canvas.height;
    const RADIUS = 20;
    const DIAMETER = RADIUS * 2;
    const COLS = 16;
    const DX = 48;
    const DY = 42;
    const TOP = 48;
    const SHOOTER_X = WIDTH / 2;
    const SHOOTER_Y = 638;
    const DANGER_Y = 580;
    const SHOT_INITIAL_SPEED = 140;
    const SHOT_ACCELERATION = 1700;
    const SHOT_MAX_SPEED = 850;
    const BASE_X = (WIDTH - ((COLS - 1) * DX + DIAMETER)) / 2 + RADIUS;
    const SHOOTER_VALUES = [4, 6, 8, 9];
    const POP_STEP_MS = 240;
    const POP_DURATION_MS = 220;
    const DROP_STEP_MS = 90;
    const DROP_DURATION_MS = 650;
    const BUBBLE_VALUES = Array.from({length: 97}, (_, index) => index + 4)
      .filter(value => [2, 3, 4, 5, 6, 7, 8, 9].some(divisor => value % divisor === 0));
    const TWO_DIGIT_BUBBLE_VALUES = BUBBLE_VALUES.filter(value => value >= 10);
    const ONE_DIGIT_BUBBLE_VALUES = BUBBLE_VALUES.filter(value => value < 10);
    const COLORS = ["#35c7b2", "#4d9cff", "#ff9b55", "#a879f5", "#f05c9b", "#edbd37"];
    const MATCH_VALUES = TWO_DIGIT_BUBBLE_VALUES
      .filter(value => SHOOTER_VALUES.some(target => value % target === 0));

    let grid;
    let score;
    let shooterValue;
    let shotCount;
    let flight;
    let aim = {x: SHOOTER_X, y: TOP};
    let state;
    let popAnimation;
    let lastTime = 0;

    function randomItem(items) {
      return items[Math.floor(Math.random() * items.length)];
    }

    function randomBubbleValue() {
      if (Math.random() < 0.95) {
        return Math.random() < 0.78
          ? randomItem(MATCH_VALUES)
          : randomItem(TWO_DIGIT_BUBBLE_VALUES);
      }
      return randomItem(ONE_DIGIT_BUBBLE_VALUES);
    }

    function newRow() {
      return Array.from({length: COLS}, randomBubbleValue);
    }

    function newGame() {
      grid = Array.from({length: 9}, newRow);
      score = 0;
      shooterValue = randomItem(SHOOTER_VALUES);
      shotCount = 0;
      flight = null;
      popAnimation = null;
      state = "playing";
      messageEl.style.display = "none";
      updateStats();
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
      shotsLeftEl.textContent = (5 - (shotCount % 5)).toString();
    }

    function showMessage(title, detail) {
      messageEl.querySelector("strong").textContent = title;
      messageEl.querySelector("span").textContent = detail;
      messageEl.style.display = "block";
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

    function fire() {
      if (state !== "playing" || flight) return;
      const vector = targetVector(aim.x, aim.y);
      flight = {
        x: SHOOTER_X,
        y: SHOOTER_Y - RADIUS - 2,
        directionX: vector.x,
        directionY: vector.y,
        speed: SHOT_INITIAL_SPEED,
        lastUpdate: performance.now(),
        value: shooterValue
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
      return [...found].map(key => key.split(":").map(Number));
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
      popAnimation = null;
      state = "playing";
      if (!finishIfNeeded() && shotCount % 5 === 0) {
        grid.unshift(newRow());
        finishIfNeeded();
      }
      if (state === "playing") shooterValue = randomItem(SHOOTER_VALUES);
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

    function drawBubble(x, y, value, colorIndex, scale = 1, alpha = 1) {
      ctx.save();
      ctx.globalAlpha *= alpha;
      ctx.translate(x, y);
      ctx.scale(scale, scale);
      x = 0;
      y = 0;
      const color = COLORS[Math.abs(value + colorIndex) % COLORS.length];
      const gradient = ctx.createRadialGradient(x - 7, y - 9, 2, x, y, RADIUS + 2);
      gradient.addColorStop(0, "#ffffff");
      gradient.addColorStop(0.16, color);
      gradient.addColorStop(1, "#6e91b4");
      ctx.beginPath();
      ctx.arc(x, y, RADIUS, 0, Math.PI * 2);
      ctx.fillStyle = gradient;
      ctx.fill();
      ctx.lineWidth = 1.5;
      ctx.strokeStyle = "#ffffffd9";
      ctx.stroke();
      ctx.fillStyle = "#ffffff";
      ctx.font = `700 ${value >= 100 ? 11 : value >= 10 ? 13 : 15}px system-ui, sans-serif`;
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.shadowColor = "#294361";
      ctx.shadowBlur = 4;
      ctx.fillText(value, x, y + 1);
      ctx.restore();
    }

    function drawPopEffect(item, progress) {
      const scale = 1 + progress * 0.7;
      drawBubble(item.x, item.y, item.value, item.row + item.col, scale, 1 - progress);
      ctx.save();
      ctx.globalAlpha = 1 - progress;
      ctx.fillStyle = COLORS[Math.abs(item.value + item.row + item.col) % COLORS.length];
      for (let particle = 0; particle < 8; particle++) {
        const angle = particle * Math.PI / 4;
        const distance = 12 + progress * 28;
        ctx.beginPath();
        ctx.arc(
          item.x + Math.cos(angle) * distance,
          item.y + Math.sin(angle) * distance,
          2.5 * (1 - progress) + 0.5,
          0,
          Math.PI * 2
        );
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
          drawBubble(item.x, item.y, item.value, item.row + item.col);
        } else if (item.kind === "drop") {
          if (elapsed < duration) {
            const progress = elapsed / duration;
            const fallY = item.y + progress * (HEIGHT + RADIUS - item.y);
            drawBubble(item.x + Math.sin(progress * Math.PI * 2) * 5, fallY, item.value, item.row + item.col);
          }
        } else if (elapsed < duration) {
          drawPopEffect(item, elapsed / duration);
        }
      });
    }

    function draw() {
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
          drawBubble(center.x, center.y, value, row + col);
        }
      }

      drawPopAnimation(performance.now());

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
        const path = traceTrajectory(targetVector(aim.x, aim.y), true);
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
      if (flight) drawBubble(flight.x, flight.y, flight.value, 3);
      else drawBubble(SHOOTER_X, SHOOTER_Y - 1, shooterValue, 3);

      if (state === "playing") advanceShot(performance.now());
      else if (state === "animating") updatePopAnimation(performance.now());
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
      aim = pointerPosition(event);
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

components.html(game_html, height=900, scrolling=False)
