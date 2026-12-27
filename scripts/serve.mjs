// Tiny static server for local preview: http://127.0.0.1:4173/
import { createServer } from "node:http";
import { readFile, stat } from "node:fs/promises";
import { extname, join, normalize, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = resolve(fileURLToPath(new URL("..", import.meta.url)));
const PORT = Number(process.env.PORT || 4173);
const TYPES = {
  ".html": "text/html; charset=utf-8", ".css": "text/css; charset=utf-8", ".js": "text/javascript; charset=utf-8",
  ".mjs": "text/javascript; charset=utf-8", ".json": "application/json; charset=utf-8", ".svg": "image/svg+xml",
  ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp", ".ico": "image/x-icon",
  ".woff2": "font/woff2", ".txt": "text/plain; charset=utf-8", ".xml": "application/xml; charset=utf-8", ".md": "text/markdown; charset=utf-8",
};

const server = createServer(async (req, res) => {
  try {
    const url = new URL(req.url, "http://localhost");
    let path = decodeURIComponent(url.pathname);
    const file = normalize(join(ROOT, path));
    if (!file.startsWith(ROOT)) { res.writeHead(403).end("Forbidden"); return; }
    let target = file;
    try {
      const s = await stat(target);
      if (s.isDirectory()) {
        path = path.endsWith("/") ? path + "index.html" : path + "/index.html";
        target = normalize(join(ROOT, path));
      }
    } catch (e) { /* fall through to 404 */ }
    try {
      const data = await readFile(target);
      res.writeHead(200, { "content-type": TYPES[extname(target).toLowerCase()] || "application/octet-stream", "cache-control": "no-cache" });
      res.end(data);
    } catch (e) {
      const data = await readFile(join(ROOT, "404.html")).catch(() => Buffer.from("404"));
      res.writeHead(404, { "content-type": "text/html; charset=utf-8" });
      res.end(data);
    }
  } catch (e) {
    res.writeHead(500).end("Server error");
  }
});
server.listen(PORT, "127.0.0.1", () => console.log(`Preview: http://127.0.0.1:${PORT}/`));
