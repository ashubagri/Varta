/* VARTA source-document renderer.
 * Dependency-free, escaped Markdown subset for repository-owned public documents.
 * Raw HTML is never interpreted. Links are restricted to HTTP(S), fragments and relative URLs.
 */
(function () {
  "use strict";
  function escapeHtml(value) {
    return String(value).replace(/[&<>"']/g, function (c) {
      return ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c];
    });
  }
  function safeHref(raw) {
    var value = String(raw || "").trim();
    if (!value || /[\u0000-\u001f\\]/.test(value)) return "#";
    if (/^https?:\/\//i.test(value) || value.charAt(0) === "#" || value.charAt(0) === "/" || value.indexOf("./") === 0 || value.indexOf("../") === 0) return value;
    return "#";
  }
  function inline(text) {
    var s = escapeHtml(text);
    var code = [];
    s = s.replace(/`([^`]+)`/g, function (_, v) { code.push("<code>" + v + "</code>"); return "\u0000C" + (code.length - 1) + "\u0000"; });
    s = s.replace(/\[([^\]]+)\]\(([^\s)]+)(?:\s+"([^"]*)")?\)/g, function (_, label, href, title) {
      var url = safeHref(href), external = /^https?:\/\//i.test(url);
      return '<a href="' + escapeHtml(url) + '"' + (title ? ' title="' + escapeHtml(title) + '"' : "") + (external ? ' target="_blank" rel="noopener noreferrer"' : "") + '>' + label + '</a>';
    });
    s = s.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>").replace(/__([^_]+)__/g, "<strong>$1</strong>");
    s = s.replace(/(^|[^*])\*([^*]+)\*/g, "$1<em>$2</em>").replace(/(^|[^_])_([^_]+)_/g, "$1<em>$2</em>");
    s = s.replace(/~~([^~]+)~~/g, "<del>$1</del>");
    s = s.replace(/\u0000C(\d+)\u0000/g, function (_, n) { return code[Number(n)] || ""; });
    return s;
  }
  function slug(text, used) {
    var base = text.toLowerCase().replace(/<[^>]*>/g, "").replace(/[^a-z0-9\s-]/g, "").trim().replace(/\s+/g, "-") || "section";
    var id = base, n = 2;
    while (used[id]) id = base + "-" + n++;
    used[id] = true; return id;
  }
  function splitTableRow(line) {
    var s = line.trim().replace(/^\|/, "").replace(/\|$/, ""), cells = [], part = "", escaped = false;
    for (var i = 0; i < s.length; i++) {
      var ch = s.charAt(i);
      if (ch === "|" && !escaped) { cells.push(part.trim()); part = ""; }
      else { part += ch; if (ch === "\\" && !escaped) escaped = true; else escaped = false; }
    }
    cells.push(part.trim()); return cells;
  }
  function isTableRule(line) {
    return splitTableRow(line).length > 0 && splitTableRow(line).every(function (c) { return /^:?-{3,}:?$/.test(c); });
  }
  function render(markdown) {
    var lines = String(markdown).replace(/\r/g, "").split("\n"), out = [], used = Object.create(null);
    var i = 0;
    function isBlank(s) { return !s.trim(); }
    function isBlockStart(s) { return /^(\s{0,3}#{1,6}\s|\s{0,3}> ?|\s{0,3}```|\s{0,3}([-*_])\2\2+\s*$|\s{0,3}[-*+]\s+|\s{0,3}\d+[.)]\s+)/.test(s); }
    while (i < lines.length) {
      var line = lines[i];
      if (isBlank(line)) { i++; continue; }
      var fence = line.match(/^\s{0,3}```\s*([\w-]*)/);
      if (fence) {
        var lang = fence[1], body = []; i++;
        while (i < lines.length && !/^\s{0,3}```\s*$/.test(lines[i])) body.push(lines[i++]);
        if (i < lines.length) i++;
        out.push('<pre><code' + (lang ? ' class="language-' + escapeHtml(lang) + '"' : "") + '>' + escapeHtml(body.join("\n")) + '</code></pre>'); continue;
      }
      var heading = line.match(/^\s{0,3}(#{1,6})\s+(.+?)\s*#*\s*$/);
      if (heading) {
        var level = heading[1].length, label = heading[2];
        out.push('<h' + level + ' id="' + slug(label, used) + '">' + inline(label) + '</h' + level + '>'); i++; continue;
      }
      if (/^\s{0,3}([-*_])\1\1+\s*$/.test(line)) { out.push("<hr>"); i++; continue; }
      if (/^\s{0,3}>/.test(line)) {
        var quote = [];
        while (i < lines.length && /^\s{0,3}>/.test(lines[i])) quote.push(lines[i++].replace(/^\s{0,3}>\s?/, ""));
        out.push("<blockquote>" + render(quote.join("\n")) + "</blockquote>"); continue;
      }
      if (i + 1 < lines.length && /^\s{0,3}\|/.test(line) && isTableRule(lines[i + 1])) {
        var heads = splitTableRow(line), aligns = splitTableRow(lines[i + 1]).map(function (c) { return c.charAt(0) === ":" && c.charAt(c.length - 1) === ":" ? "center" : c.charAt(c.length - 1) === ":" ? "right" : "left"; });
        var rows = []; i += 2;
        while (i < lines.length && /^\s{0,3}\|/.test(lines[i])) rows.push(splitTableRow(lines[i++]));
        var table = '<div class="doc-table-wrap" role="region" aria-label="Scrollable data table" tabindex="0"><table><thead><tr>';
        heads.forEach(function (h, n) { table += '<th scope="col" style="text-align:' + (aligns[n] || "left") + '">' + inline(h) + "</th>"; });
        table += "</tr></thead><tbody>";
        rows.forEach(function (row) { table += "<tr>"; heads.forEach(function (_, n) { table += '<td style="text-align:' + (aligns[n] || "left") + '">' + inline(row[n] || "") + "</td>"; }); table += "</tr>"; });
        out.push(table + "</tbody></table></div>"); continue;
      }
      var listMatch = line.match(/^(\s*)([-*+]\s+|\d+[.)]\s+)(.*)$/);
      if (listMatch) {
        var stack = [], listHtml = "", currentIndent = -1;
        while (i < lines.length) {
          var m = lines[i].match(/^(\s*)([-*+]\s+|\d+[.)]\s+)(.*)$/);
          if (!m) break;
          var indent = m[1].replace(/\t/g, "    ").length, ordered = /^\d/.test(m[2]), tag = ordered ? "ol" : "ul", item = m[3];
          if (!stack.length) { stack.push({ indent: indent, tag: tag, first: true }); listHtml += "<" + tag + ">"; }
          else if (indent > stack[stack.length - 1].indent) { stack.push({ indent: indent, tag: tag, first: true }); listHtml += "<" + tag + ">"; }
          else {
            while (stack.length && indent < stack[stack.length - 1].indent) { var closed = stack.pop(); listHtml += "</" + closed.tag + "></li>"; }
            if (stack.length && indent === stack[stack.length - 1].indent && tag !== stack[stack.length - 1].tag) { var old = stack.pop(); listHtml += "</" + old.tag + "></li><" + tag + ">"; stack.push({ indent: indent, tag: tag, first: true }); }
            else if (stack.length && indent === stack[stack.length - 1].indent && !stack[stack.length - 1].first) listHtml += "</li>";
          }
          var top = stack[stack.length - 1]; top.first = false;
          var task = item.match(/^\[([ xX])\]\s+(.*)$/);
          if (task) listHtml += '<li class="task-item"><input type="checkbox" disabled' + (task[1].toLowerCase() === "x" ? " checked" : "") + ' aria-label="' + escapeHtml(task[2]) + '"> ' + inline(task[2]);
          else listHtml += "<li>" + inline(item);
          i++;
          if (i < lines.length && /^\s{2,}\S/.test(lines[i]) && !/^(\s*)([-*+]\s+|\d+[.)]\s+)/.test(lines[i])) {
            var continuation = [];
            while (i < lines.length && /^\s{2,}\S/.test(lines[i]) && !/^(\s*)([-*+]\s+|\d+[.)]\s+)/.test(lines[i])) continuation.push(lines[i++].trim());
            listHtml += " " + inline(continuation.join(" "));
          }
        }
        while (stack.length) { var end = stack.pop(); listHtml += "</li></" + end.tag + ">"; }
        out.push(listHtml); continue;
      }
      var para = [line.trim()]; i++;
      while (i < lines.length && !isBlank(lines[i]) && !isBlockStart(lines[i]) && !(i + 1 < lines.length && /^\s{0,3}\|/.test(lines[i]) && isTableRule(lines[i + 1]))) para.push(lines[i++].trim());
      out.push("<p>" + inline(para.join(" ")) + "</p>");
    }
    return out.join("\n");
  }
  window.VartaMarkdown = { render: render };
})();