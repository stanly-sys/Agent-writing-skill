#!/usr/bin/env node
// Installer for the writing-skill agent skill. No dependencies: Node.js 18 or later.
//
//   npx github:stanly-sys/Agent-writing-skill                     interactive: pick agents, scope, confirm
//   npx github:stanly-sys/Agent-writing-skill --agent claude-code,codex --global --yes
//   npx github:stanly-sys/Agent-writing-skill --list              show supported agents and their folders
//   npx github:stanly-sys/Agent-writing-skill --zip               make writing-skill.zip for apps that take uploads
//   npx github:stanly-sys/Agent-writing-skill --uninstall         remove it again
"use strict";

const fs = require("fs");
const os = require("os");
const path = require("path");
const readline = require("readline");

const SKILL = "writing-skill";
const SRC = path.resolve(__dirname, "..", "skills", SKILL);
const PKG = (() => { try { return require("../package.json"); } catch { return { version: "" }; } })();
const HOME = os.homedir();

// ------------------------------------------------------------------ agents
// global: user-level skills folder. project: folder inside the current project. detect: folder that shows the agent is installed.
const AGENTS = [
  { id: "claude-code",    name: "Claude Code",            global: "~/.claude/skills",             project: ".claude/skills",   detect: ["~/.claude"] },
  { id: "codex",          name: "OpenAI Codex",           global: "~/.agents/skills",             project: ".agents/skills",   detect: ["~/.codex"] },
  { id: "gemini-cli",     name: "Gemini CLI",             global: "~/.gemini/skills",             project: ".agents/skills",   detect: ["~/.gemini"] },
  { id: "github-copilot", name: "GitHub Copilot",         global: "~/.copilot/skills",            project: ".agents/skills",   detect: ["~/.copilot"] },
  { id: "cursor",         name: "Cursor",                 global: "~/.cursor/skills",             project: ".agents/skills",   detect: ["~/.cursor"] },
  { id: "opencode",       name: "OpenCode",               global: "~/.config/opencode/skills",    project: ".agents/skills",   detect: ["~/.config/opencode"] },
  { id: "windsurf",       name: "Windsurf",               global: "~/.codeium/windsurf/skills",   project: ".windsurf/skills", detect: ["~/.codeium/windsurf"] },
  { id: "antigravity",    name: "Google Antigravity",     global: "~/.gemini/config/skills",      project: ".agents/skills",   detect: ["~/.gemini/antigravity"] },
  { id: "amp",            name: "Amp",                    global: "~/.config/agents/skills",      project: ".agents/skills",   detect: ["~/.config/amp"] },
  { id: "universal",      name: "Cline, Warp, Zed, Kimi and other .agents tools", global: "~/.agents/skills", project: ".agents/skills", detect: ["~/.cline"] },
  { id: "droid",          name: "Factory Droid",          global: "~/.factory/skills",            project: ".agents/skills",   detect: ["~/.factory"] },
  { id: "goose",          name: "Goose",                  global: "~/.config/goose/skills",       project: ".goose/skills",    detect: ["~/.config/goose"] },
  { id: "kiro-cli",       name: "Kiro",                   global: "~/.kiro/skills",               project: ".kiro/skills",     detect: ["~/.kiro"] },
  { id: "roo",            name: "Roo Code",               global: "~/.roo/skills",                project: ".roo/skills",      detect: ["~/.roo"] },
  { id: "qwen-code",      name: "Qwen Code",              global: "~/.qwen/skills",               project: ".qwen/skills",     detect: ["~/.qwen"] },
  { id: "continue",       name: "Continue",               global: "~/.continue/skills",           project: ".continue/skills", detect: ["~/.continue"] },
  { id: "junie",          name: "Junie (JetBrains)",      global: "~/.junie/skills",              project: ".junie/skills",    detect: ["~/.junie"] },
  { id: "trae",           name: "Trae",                   global: "~/.trae/skills",               project: ".trae/skills",     detect: ["~/.trae"] },
  { id: "openhands",      name: "OpenHands",              global: "~/.openhands/skills",          project: ".openhands/skills", detect: ["~/.openhands"] },
  { id: "zip",            name: "Claude.ai, Claude Desktop, ChatGPT or another app: make an upload .zip", zip: true },
];

const expand = (p) => (p.startsWith("~/") ? path.join(HOME, p.slice(2)) : p);
const detected = (a) => (a.detect || []).some((d) => fs.existsSync(expand(d)));

// ------------------------------------------------------------------ terminal styling
const TTY = process.stdout.isTTY && process.stdin.isTTY;
let COLOR = process.stdout.isTTY && !process.env.NO_COLOR && !process.argv.includes("--no-color");
const TRUE_COLOR = /truecolor|24bit/i.test(process.env.COLORTERM || "") || !!process.env.WT_SESSION || process.platform === "win32";
const sgr = (code) => (s) => (COLOR ? `\x1b[${code}m${s}\x1b[0m` : String(s));
const c = { bold: sgr("1"), dim: sgr("2"), green: sgr("32"), yellow: sgr("33"), red: sgr("31"), cyan: sgr("36"), magenta: sgr("35"), inverse: sgr("7") };
const rgb = (r, g, b, s) => (!COLOR ? s : TRUE_COLOR ? `\x1b[38;2;${r};${g};${b}m${s}\x1b[0m` : `\x1b[36m${s}\x1b[0m`);

const FONT = {
  W: ["██╗    ██╗", "██║    ██║", "██║ █╗ ██║", "██║███╗██║", "╚███╔███╔╝", " ╚══╝╚══╝ "],
  R: ["██████╗ ", "██╔══██╗", "██████╔╝", "██╔══██╗", "██║  ██║", "╚═╝  ╚═╝"],
  I: ["██╗", "██║", "██║", "██║", "██║", "╚═╝"],
  T: ["████████╗", "╚══██╔══╝", "   ██║   ", "   ██║   ", "   ██║   ", "   ╚═╝   "],
  N: ["███╗   ██╗", "████╗  ██║", "██╔██╗ ██║", "██║╚██╗██║", "██║ ╚████║", "╚═╝  ╚═══╝"],
  G: [" ██████╗ ", "██╔════╝ ", "██║  ███╗", "██║   ██║", "╚██████╔╝", " ╚═════╝ "],
  S: ["███████╗", "██╔════╝", "███████╗", "╚════██║", "███████║", "╚══════╝"],
  K: ["██╗  ██╗", "██║ ██╔╝", "█████╔╝ ", "██╔═██╗ ", "██║  ██╗", "╚═╝  ╚═╝"],
  L: ["██╗     ", "██║     ", "██║     ", "██║     ", "███████╗", "╚══════╝"],
};

function bigWord(word) {
  return [0, 1, 2, 3, 4, 5].map((row) => word.split("").map((ch) => FONT[ch][row]).join(" "));
}

// colour each column along a gradient (amber -> rose -> violet -> cyan)
const STOPS = [[255, 190, 70], [255, 90, 120], [170, 90, 255], [60, 200, 255]];
function gradient(line, width, rowShift = 0) {
  if (!COLOR) return line;
  let out = "";
  [...line].forEach((ch, i) => {
    if (ch === " ") { out += ch; return; }
    const t = Math.min(1, Math.max(0, (i + rowShift) / Math.max(1, width - 1))) * (STOPS.length - 1);
    const k = Math.min(STOPS.length - 2, Math.floor(t)), f = t - k;
    const [r, g, b] = STOPS[k].map((v, j) => Math.round(v + (STOPS[k + 1][j] - v) * f));
    out += rgb(r, g, b, ch);
  });
  return out;
}

function banner() {
  const cols = process.stdout.columns || 80;
  const top = bigWord("WRITING"), bottom = bigWord("SKILL");
  const width = Math.max(top[0].length, bottom[0].length);
  const pad = (s) => " ".repeat(Math.max(0, Math.floor((Math.min(cols, 100) - s.length) / 2))) + s;
  console.log("");
  if (cols < width + 2) {
    console.log("  " + c.bold(gradient("W R I T I N G   S K I L L", 25)));
  } else {
    const frame = "✦ ─────────────────────────────────────────────────────── ✦";
    console.log(pad(c.dim(frame)));
    top.forEach((l, r) => console.log(gradient(pad(l), Math.min(cols, 100), r)));
    console.log("");
    bottom.forEach((l, r) => console.log(gradient(pad(l), Math.min(cols, 100), r + 6)));
    console.log(pad(c.dim(frame)));
  }
  const tag = "Essays · Reports · Letters · Memos · Proposals · ER diagrams";
  console.log(pad(c.bold(tag)));
  console.log(pad(c.dim(`agent skill installer${PKG.version ? "  v" + PKG.version : ""}`)));
  console.log("");
}

// ------------------------------------------------------------------ interactive prompts
function keypressSession(render, onKey) {
  return new Promise((resolve) => {
    readline.emitKeypressEvents(process.stdin);
    process.stdin.setRawMode(true);
    process.stdin.resume();
    process.stdout.write("\x1b[?25l");
    let lines = 0;
    const draw = () => {
      if (lines) process.stdout.write(`\x1b[${lines}A\x1b[0J`);
      const text = render();
      process.stdout.write(text + "\n");
      lines = text.split("\n").length;
    };
    const done = (value) => {
      process.stdin.removeListener("keypress", handler);
      process.stdin.setRawMode(false);
      process.stdin.pause();
      process.stdout.write("\x1b[?25h");
      resolve(value);
    };
    const handler = (str, key = {}) => {
      if (key.ctrl && key.name === "c") { process.stdout.write("\x1b[?25h\n"); console.log(c.yellow("  Cancelled. Nothing was installed.")); process.exit(130); }
      const r = onKey(str, key);
      if (r !== undefined) { draw(); done(r); } else draw();
    };
    process.stdin.on("keypress", handler);
    draw();
  });
}

function step(n, total, title) {
  return `${c.magenta("◆")} ${c.bold(`Step ${n} of ${total}`)}  ${title}`;
}

async function pickAgents() {
  const items = AGENTS.map((a) => ({ a, on: !a.zip && detected(a), found: !a.zip && detected(a) }));
  if (!items.some((i) => i.on)) items[0].on = true;               // nothing detected: suggest Claude Code
  let cur = 0, warn = "";
  return keypressSession(() => {
    const out = [step(1, 3, "Which agents should get the skill?"),
      c.dim("  ↑/↓ move · space select · a select all · enter continue"), ""];
    items.forEach((it, i) => {
      const box = it.on ? c.green("◉") : c.dim("◯");
      const ptr = i === cur ? c.cyan("❯") : " ";
      const label = i === cur ? c.bold(it.a.name) : it.a.name;
      const note = it.found ? c.green("  detected") : "";
      out.push(` ${ptr} ${box} ${label}${note}`);
    });
    if (warn) out.push("", c.yellow("  " + warn));
    return out.join("\n");
  }, (str, key) => {
    warn = "";
    if (key.name === "up" || str === "k") cur = (cur - 1 + items.length) % items.length;
    else if (key.name === "down" || str === "j") cur = (cur + 1) % items.length;
    else if (key.name === "space") items[cur].on = !items[cur].on;
    else if (str === "a") { const all = items.every((i) => i.on); items.forEach((i) => (i.on = !all)); }
    else if (key.name === "return") {
      const chosen = items.filter((i) => i.on).map((i) => i.a);
      if (chosen.length) return chosen;
      warn = "Select at least one agent with space.";
    }
    return undefined;
  });
}

async function pickOne(n, total, title, options) {
  let cur = 0;
  return keypressSession(() => {
    const out = [step(n, total, title), c.dim("  ↑/↓ move · enter choose"), ""];
    options.forEach((o, i) => {
      const ptr = i === cur ? c.cyan("❯") : " ";
      const dot = i === cur ? c.green("●") : c.dim("○");
      out.push(` ${ptr} ${dot} ${i === cur ? c.bold(o.label) : o.label}  ${c.dim(o.hint || "")}`);
    });
    return out.join("\n");
  }, (str, key) => {
    if (key.name === "up" || str === "k") cur = (cur - 1 + options.length) % options.length;
    else if (key.name === "down" || str === "j") cur = (cur + 1) % options.length;
    else if (key.name === "return") return options[cur].value;
    return undefined;
  });
}

async function confirm(question, def = true) {
  const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
  const answer = await new Promise((r) => rl.question(`${c.magenta("◆")} ${question} ${c.dim(def ? "(Y/n)" : "(y/N)")} `, r));
  rl.close();
  const a = answer.trim().toLowerCase();
  return a ? a.startsWith("y") : def;
}

// ------------------------------------------------------------------ install / remove
function targetsFor(agents, scope) {
  const map = new Map();                              // dedupe agents that share a folder
  for (const a of agents.filter((x) => !x.zip)) {
    const base = scope === "project" ? path.resolve(process.cwd(), a.project) : expand(a.global);
    const dest = path.join(base, SKILL);
    if (!map.has(dest)) map.set(dest, []);
    map.get(dest).push(a.name);
  }
  return [...map.entries()].map(([dest, names]) => ({ dest, names }));
}

function isOurSkill(dir) {
  try { return /^name:\s*writing-skill\s*$/m.test(fs.readFileSync(path.join(dir, "SKILL.md"), "utf8")); } catch { return false; }
}

function install(targets) {
  let ok = 0;
  for (const t of targets) {
    try {
      if (fs.existsSync(t.dest)) {
        if (!isOurSkill(t.dest)) throw new Error("a different folder with this name already exists there; remove it first");
        fs.rmSync(t.dest, { recursive: true, force: true });
      }
      fs.mkdirSync(path.dirname(t.dest), { recursive: true });
      fs.cpSync(SRC, t.dest, { recursive: true });
      if (process.platform !== "win32") {
        for (const f of fs.readdirSync(path.join(t.dest, "scripts"))) fs.chmodSync(path.join(t.dest, "scripts", f), 0o755);
      }
      console.log(`  ${c.green("✔")} ${t.names.join(", ")}  ${c.dim("→ " + t.dest)}`);
      ok++;
    } catch (e) {
      console.log(`  ${c.red("✖")} ${t.names.join(", ")}  ${c.dim(t.dest)}\n    ${c.red(e.message)}`);
    }
  }
  return ok;
}

function uninstall(targets) {
  for (const t of targets) {
    if (!fs.existsSync(t.dest)) { console.log(`  ${c.dim("·")} ${t.names.join(", ")}  ${c.dim("not installed")}`); continue; }
    if (!isOurSkill(t.dest)) { console.log(`  ${c.yellow("!")} ${t.dest}  ${c.dim("is not this skill; left alone")}`); continue; }
    fs.rmSync(t.dest, { recursive: true, force: true });
    console.log(`  ${c.green("✔")} removed ${c.dim(t.dest)}`);
  }
}

// ---------------- minimal ZIP writer (stored, no compression): enough for skill uploads
const CRC_TABLE = (() => {
  const t = new Uint32Array(256);
  for (let n = 0; n < 256; n++) { let k = n; for (let i = 0; i < 8; i++) k = k & 1 ? 0xedb88320 ^ (k >>> 1) : k >>> 1; t[n] = k >>> 0; }
  return t;
})();
const crc32 = (buf) => { let c2 = 0xffffffff; for (const b of buf) c2 = CRC_TABLE[(c2 ^ b) & 0xff] ^ (c2 >>> 8); return (c2 ^ 0xffffffff) >>> 0; };

function walk(dir, base = dir) {
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap((e) => {
    const p = path.join(dir, e.name);
    return e.isDirectory() ? walk(p, base) : [path.relative(base, p)];
  }).sort();
}

function makeZip(outFile) {
  const now = new Date();
  const dosTime = (now.getHours() << 11) | (now.getMinutes() << 5) | (now.getSeconds() >> 1);
  const dosDate = ((now.getFullYear() - 1980) << 9) | ((now.getMonth() + 1) << 5) | now.getDate();
  const locals = [], centrals = [];
  let offset = 0;
  for (const rel of walk(SRC)) {
    const name = Buffer.from(`${SKILL}/${rel.split(path.sep).join("/")}`, "utf8");
    const data = fs.readFileSync(path.join(SRC, rel));
    const crc = crc32(data);
    const lh = Buffer.alloc(30);
    lh.writeUInt32LE(0x04034b50, 0); lh.writeUInt16LE(20, 4); lh.writeUInt16LE(0x0800, 6); lh.writeUInt16LE(0, 8);
    lh.writeUInt16LE(dosTime, 10); lh.writeUInt16LE(dosDate, 12); lh.writeUInt32LE(crc, 14);
    lh.writeUInt32LE(data.length, 18); lh.writeUInt32LE(data.length, 22); lh.writeUInt16LE(name.length, 26); lh.writeUInt16LE(0, 28);
    const ch = Buffer.alloc(46);
    ch.writeUInt32LE(0x02014b50, 0); ch.writeUInt16LE(20, 4); ch.writeUInt16LE(20, 6); ch.writeUInt16LE(0x0800, 8); ch.writeUInt16LE(0, 10);
    ch.writeUInt16LE(dosTime, 12); ch.writeUInt16LE(dosDate, 14); ch.writeUInt32LE(crc, 16);
    ch.writeUInt32LE(data.length, 20); ch.writeUInt32LE(data.length, 24); ch.writeUInt16LE(name.length, 28);
    ch.writeUInt32LE(0, 30); ch.writeUInt32LE(0, 34); ch.writeUInt32LE(0, 38); ch.writeUInt32LE(offset, 42);
    locals.push(lh, name, data); centrals.push(ch, name);
    offset += lh.length + name.length + data.length;
  }
  const cd = Buffer.concat(centrals);
  const end = Buffer.alloc(22);
  end.writeUInt32LE(0x06054b50, 0); end.writeUInt16LE(centrals.length / 2, 8); end.writeUInt16LE(centrals.length / 2, 10);
  end.writeUInt32LE(cd.length, 12); end.writeUInt32LE(offset, 16);
  fs.writeFileSync(outFile, Buffer.concat([...locals, cd, end]));
  console.log(`  ${c.green("✔")} upload file  ${c.dim("→ " + outFile)}`);
}

// ------------------------------------------------------------------ command line
function parseArgs(argv) {
  const o = { agents: [], scope: null, yes: false, list: false, help: false, uninstall: false, zip: null };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "-a" || a === "--agent" || a === "--agents") { while (argv[i + 1] && !argv[i + 1].startsWith("-")) o.agents.push(...argv[++i].split(",")); }
    else if (a.startsWith("--agent=")) o.agents.push(...a.split("=")[1].split(","));
    else if (a === "-g" || a === "--global") o.scope = "global";
    else if (a === "-p" || a === "--project") o.scope = "project";
    else if (a === "-y" || a === "--yes") o.yes = true;
    else if (a === "-l" || a === "--list") o.list = true;
    else if (a === "-h" || a === "--help") o.help = true;
    else if (a === "--uninstall" || a === "--remove") o.uninstall = true;
    else if (a === "--zip") o.zip = argv[i + 1] && !argv[i + 1].startsWith("-") ? argv[++i] : `${SKILL}.zip`;
    else if (a === "--no-color") COLOR = false;
    else { console.error(c.red(`Unknown option: ${a}`)); o.help = true; }
  }
  o.agents = o.agents.map((s) => s.trim()).filter(Boolean);
  return o;
}

function help() {
  console.log(`${c.bold("Usage")}
  npx github:stanly-sys/Agent-writing-skill [options]

${c.bold("Options")}
  -a, --agent <ids>   agents to install for, comma separated (see --list), or "all"
  -g, --global        install for your user account (all projects)   ${c.dim("[default]")}
  -p, --project       install into the current project folder only
  -y, --yes           no questions; with no --agent, installs for the agents found on this computer
      --zip [file]    also write ${SKILL}.zip for Claude.ai, Claude Desktop, ChatGPT and other upload apps
      --uninstall     remove the skill from the chosen agents
  -l, --list          list supported agents and their folders
  -h, --help          show this help
`);
}

function list() {
  console.log(c.bold("Supported agents\n"));
  for (const a of AGENTS) {
    if (a.zip) { console.log(`  ${c.cyan("zip".padEnd(15))} ${a.name}`); continue; }
    console.log(`  ${c.cyan(a.id.padEnd(15))} ${a.name}${detected(a) ? c.green("  (detected)") : ""}`);
    console.log(`  ${"".padEnd(15)} ${c.dim("global: " + a.global + "/" + SKILL + "   project: " + a.project + "/" + SKILL)}`);
  }
}

async function main() {
  const o = parseArgs(process.argv.slice(2));
  if (!fs.existsSync(path.join(SRC, "SKILL.md"))) { console.error(c.red(`Skill files not found at ${SRC}`)); process.exit(1); }
  if (o.help) { banner(); help(); return; }
  if (o.list) { banner(); list(); return; }
  banner();

  // which agents
  let agents;
  if (o.agents.length) {
    if (o.agents.includes("all")) agents = AGENTS.filter((a) => !a.zip);
    else {
      const unknown = o.agents.filter((id) => !AGENTS.some((a) => a.id === id));
      if (unknown.length) { console.error(c.red(`Unknown agent: ${unknown.join(", ")}. Run with --list to see the ids.`)); process.exit(1); }
      agents = AGENTS.filter((a) => o.agents.includes(a.id));
    }
  } else if (o.yes || !TTY) {
    agents = AGENTS.filter((a) => !a.zip && detected(a));
    if (!agents.length) {
      if (!TTY && !o.yes) { help(); console.error(c.red("Not an interactive terminal: pass --agent <ids> (and --yes).")); process.exit(1); }
      agents = AGENTS.filter((a) => a.id === "claude-code");
    }
  } else {
    agents = await pickAgents();
    console.log("");
  }
  if (o.zip && !agents.some((a) => a.zip)) agents.push(AGENTS.find((a) => a.zip));
  const folderAgents = agents.filter((a) => !a.zip);

  // scope
  let scope = o.scope;
  if (!scope && folderAgents.length && TTY && !o.yes) {
    scope = await pickOne(2, 3, "Where should it be installed?", [
      { label: "Global", hint: "your user folder, available in every project", value: "global" },
      { label: "This project", hint: process.cwd(), value: "project" },
    ]);
    console.log("");
  }
  scope = scope || "global";

  const targets = targetsFor(folderAgents, scope);
  const zipFile = agents.some((a) => a.zip) ? path.resolve(process.cwd(), typeof o.zip === "string" ? o.zip : `${SKILL}.zip`) : null;

  // summary and confirmation
  console.log(`${c.magenta("◆")} ${c.bold(o.uninstall ? "Step 3 of 3  Remove from" : "Step 3 of 3  Review")}`);
  for (const t of targets) console.log(`  ${c.cyan("•")} ${t.names.join(", ")}\n    ${c.dim(t.dest)}${fs.existsSync(t.dest) ? c.yellow("  (will be replaced)") : ""}`);
  if (zipFile && !o.uninstall) console.log(`  ${c.cyan("•")} Upload file\n    ${c.dim(zipFile)}`);
  console.log("");
  if (!o.yes && TTY && !(await confirm(o.uninstall ? "Remove it?" : "Install now?"))) { console.log(c.yellow("  Cancelled. Nothing was changed.")); return; }

  if (o.uninstall) { uninstall(targets); console.log(""); return; }
  console.log("");
  const ok = install(targets);
  if (zipFile) makeZip(zipFile);
  console.log("");
  if (ok === targets.length) console.log(c.green(c.bold("  ✦ Done. Restart your agent so it loads the skill.")));
  else console.log(c.yellow(`  Installed ${ok} of ${targets.length}. See the errors above.`));
  if (zipFile) console.log(c.dim(`  Upload ${path.basename(zipFile)} in the app's skills or project settings (for example Claude: Settings → Capabilities → Skills).`));
  console.log(c.dim("  Optional tools the skill's scripts use: Node.js + docx, Python 3 + matplotlib, Pillow, PyMuPDF; LibreOffice or Word for PDF."));
  console.log("");
}

main().catch((e) => { process.stdout.write("\x1b[?25h"); console.error(c.red(e.stack || e.message)); process.exit(1); });
