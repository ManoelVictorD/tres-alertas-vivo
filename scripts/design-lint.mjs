import { readFileSync } from "node:fs";
const css = readFileSync("assets/style.css", "utf8");
const html = readFileSync("index.html", "utf8");
const proibidas = ["#0a1628", "#00d4b8"];
for (const cor of proibidas) {
  if (css.toLowerCase().includes(cor)) throw new Error("paleta proibida: " + cor);
}
if (!html.includes('lang="pt-BR"')) throw new Error("html sem pt-BR");
if (!html.includes("viewport")) throw new Error("html sem viewport");
if (css.includes("\u2014") || html.includes("\u2014")) {
  throw new Error("travessão no material");
}
console.log("design-lint ok: identidade própria, pt-BR, responsivo");
