// WHERE-THE-NOVEL-LIVES.json, at the top of the repository, is a signpost. It holds no
// story: it names the version of the book right now, the spreadsheets that
// are the bones of the story, and the one Doc whose words are edited. This
// makes the map of copies agree with it, so nothing else can name a different
// current copy.

/**
 * @param {{asOf?: string, versions?: string[], instances?: any[]}} instances the map in instances.json
 * @param {{version: string, words: string, kind?: string, set?: string}} signpost WHERE-THE-NOVEL-LIVES.json
 * @returns the map, with exactly one copy marked current: the one WHERE-THE-NOVEL-LIVES.json names
 */
export function withSignpost(instances, signpost) {
  const { version, words, kind = 'google-doc', set } = signpost ?? {};
  if (!version || !words) throw new Error('WHERE-THE-NOVEL-LIVES.json needs both "version" and "words"');
  const map = JSON.parse(JSON.stringify(instances));
  map.versions = map.versions ?? [];
  if (!map.versions.includes(version)) map.versions.push(version);
  if (set) map.asOf = set;
  let found = false;
  map.instances = (map.instances ?? []).map((copy) => {
    const { current, ...rest } = copy;
    if (!found && (copy.title === words || copy.path === words)) {
      found = true;
      return { ...rest, holds: version, current: true };
    }
    return rest;
  });
  if (!found) {
    map.instances.push({
      id: 'words-doc',
      kind,
      title: words,
      holds: version,
      current: true,
      role: 'The one Doc whose words are edited, named in WHERE-THE-NOVEL-LIVES.json.'
    });
  }
  return map;
}
