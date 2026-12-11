// Builds index.html: the opening (countdown and one button), the new site behind it, and the documents it opens.
// Everything is in parts/. Run: node arg/sts4/build.cjs
// The earlier build, which reused the live site's home page (snapshot/), is in git history before this commit.
const fs = require('fs'), path = require('path');
const D = __dirname, rd = f => fs.readFileSync(path.join(D, f), 'utf8');
const SURVIVE = 'https://thecoffeejesus.com/book-sample/';   // stand-in, waiting on the author
const html = `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Surviving the Singularity</title>
<meta name="claude:search" content="A dark page that opens on a large live countdown to AGI, Thanksgiving 2027, with one Enter button. Behind it, a broadcast-style page: a running order of five invented companies with their status, then found pieces from each company with a note from someone called E.M. breaking through, a list with blacked-out stages, and a SURVIVE button. Tapping anything opens a short document. An in-world site for a story, like an alternate reality game.">
<meta name="color-scheme" content="dark">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
<style>
${rd('parts/style.css')}
</style>
</head>
<body>
${rd('parts/opening.html')}
${rd('parts/site.html').replaceAll('SURVIVE_URL', SURVIVE)}
${rd('parts/chrome.html')}
<script>
${rd('parts/app.js')}
</script>
</body>
</html>
`;
fs.writeFileSync(path.join(D, 'index.html'), html);
console.log('index.html', html.length, 'bytes');
