// Builds index.html: the opening (countdown and one button), the new site behind it, and the documents it opens.
// Everything is in parts/. Run: node arg/sts4/build.cjs
// The earlier build, which reused the live site's home page (snapshot/), is in git history before this commit.
const fs = require('fs'), path = require('path');
const D = __dirname, rd = f => fs.readFileSync(path.join(D, f), 'utf8');
const SURVIVE = 'https://thecoffeejesus.com/book-sample/';   // stand-in, waiting on the author
const T = JSON.parse(rd('parts/tokens.json'));
const vars = Object.entries(T).filter(([k]) => !k.startsWith('$')).flatMap(([, g]) => Object.entries(g).filter(([k]) => !k.startsWith('$')).map(([k, t]) => `--${k}:${Array.isArray(t.$value) ? `cubic-bezier(${t.$value.join(',')})` : t.$value}`));
const css = rd('parts/style.css').replace('/*TOKENS*/', `:root{${vars.join(';')}}`);
const html = `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Surviving the Singularity</title>
<meta name="claude:search" content="A dark one-screen page: a large live countdown to AGI, Thanksgiving 2027, and one Enter button. Enter shows a short overheard exchange about the bet, a note found on a coffee machine signed E.M., and one SURVIVE button. An in-world page for a story, like an alternate reality game, made to be the link in a social media bio.">
<meta name="color-scheme" content="dark">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
<style>
${css}
</style>
</head>
<body>
${rd('parts/opening.html')}
${rd('parts/site.html').replaceAll('SURVIVE_URL', SURVIVE)}
<script src="vendor/numberflow.js"></script>
<script>
${rd('parts/app.js')}
</script>
</body>
</html>
`;
fs.writeFileSync(path.join(D, 'index.html'), html);
console.log('index.html', html.length, 'bytes');
