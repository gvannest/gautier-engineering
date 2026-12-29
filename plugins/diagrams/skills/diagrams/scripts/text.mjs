#!/usr/bin/env node
// Draw a Mermaid file as plain text, for terminals that show neither SVG nor
// Mermaid. Usage: node text.mjs FILE.mmd
// Exits with 1 when the text is not fit to show; the reason is on stderr.
import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, readFileSync } from "node:fs";
import { homedir } from "node:os";
import { join } from "node:path";
import { pathToFileURL } from "node:url";

const VERSION = "1.1.3";
const MAX_WIDTH = 90;

const fail = (message) => {
  console.error(message);
  process.exit(1);
};

const file = process.argv[2];
if (!file) fail("Usage: node text.mjs FILE.mmd");

const cache = join(homedir(), ".cache", "diagrams-skill", VERSION);
const entry = join(cache, "node_modules", "beautiful-mermaid", "dist", "index.js");
if (!existsSync(entry)) {
  mkdirSync(cache, { recursive: true });
  try {
    execFileSync("npm", ["install", "--prefix", cache, "--ignore-scripts",
      "--no-audit", "--no-fund", `beautiful-mermaid@${VERSION}`], { stdio: "pipe" });
  } catch (error) {
    fail(`Could not install beautiful-mermaid: ${error.stderr || error.message}`);
  }
}
const { renderMermaidASCII } = await import(pathToFileURL(entry));

// Colored frames (rect ... end) mean nothing in text.
const withoutRects = (mermaid) => {
  const open = [];
  return mermaid.split("\n").filter((line) => {
    const word = line.trim().split(/\s/)[0];
    if (/^(rect|loop|alt|opt|par|critical|break|box)$/.test(word)) open.push(word);
    else if (word === "end") return open.pop() !== "rect";
    return word !== "rect";
  }).join("\n");
};
const source = withoutRects(readFileSync(file, "utf8"));
const type = source.split("\n").map((l) => l.trim())
  .find((l) => l && !l.startsWith("%%"))?.split(/\s/)[0] ?? "";
if (type.startsWith("stateDiagram"))
  fail("State diagrams come out garbled: rewrite it as a flowchart, one box per state.");

if (type === "erDiagram")
  fail("ER diagrams come out garbled: draw it by hand.");

let text;
try {
  text = renderMermaidASCII(source, { colorMode: "none", paddingX: 3, paddingY: 1, boxBorderPadding: 0 });
} catch (error) {
  fail(`Cannot draw "${type}" as text: ${error.message}`);
}

let lines = text.split("\n").map((l) => l.trimEnd()).filter(Boolean);
// Rows holding only lifelines make a sequence twice as tall for nothing.
if (type === "sequenceDiagram") lines = lines.filter((l) => !/^[\s│]+$/.test(l));
console.log(lines.join("\n"));

const problems = [];
const width = Math.max(...lines.map((l) => [...l].length));
if (width > MAX_WIDTH) problems.push(`${width} columns wide, over ${MAX_WIDTH}: shorten labels or use fewer columns.`);
const labels = type === "sequenceDiagram"
  ? [...source.matchAll(/^\s*(?:Note [^:]+|\S+?-[-.>x)]*[^:]*):\s*(.+)$/gim)].map((m) => m[1])
  : [...source.matchAll(/\|([^|\n]+)\||[[({]+([^\][(){}|\n]+)[\])}]+/g)].map((m) => m[1] ?? m[2]);
const shown = lines.join("\n");
for (const label of labels) {
  const clean = label.trim().replace(/^"|"$/g, "");
  if (!/<br/i.test(clean) && !shown.includes(clean)) problems.push(`Label lost: "${clean}"`);
}
if (problems.length) fail(problems.join("\n"));
