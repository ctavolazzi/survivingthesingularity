// WHERE-THE-NOVEL-LIVES.json, at the top of the repository, holds the two facts every
// session needs first: the version of the book right now, and the one file
// that is edited. This makes the map of copies agree with it, so nothing else
// can name a different current copy.

/**
 * @param {{asOf?: string, versions?: string[], instances?: any[]}} instances the map in instances.json
 * @param {{version: string, words: string, kind?: string, set?: string}} manuscript WHERE-THE-NOVEL-LIVES.json
 * @returns the map, with exactly one copy marked current: the one WHERE-THE-NOVEL-LIVES.json names
 */
export function withManuscript(instances, manuscript) {
  const { version, words: source, kind = 'google-doc', set } = manuscript ?? {};
  if (!version || !source) throw new Error('WHERE-THE-NOVEL-LIVES.json needs both "version" and "words"');
  const map = JSON.parse(JSON.stringify(instances));
  map.versions = map.versions ?? [];
  if (!map.versions.includes(version)) map.versions.push(version);
  if (set) map.asOf = set;
  let found = false;
  map.instances = (map.instances ?? []).map((copy) => {
    const { current, ...rest } = copy;
    if (!found && (copy.title === source || copy.path === source)) {
      found = true;
      return { ...rest, holds: version, current: true };
    }
    return rest;
  });
  if (!found) {
    map.instances.push({
      id: 'manuscript-source',
      kind,
      title: source,
      holds: version,
      current: true,
      role: 'The one Doc whose words are edited, named in WHERE-THE-NOVEL-LIVES.json.'
    });
  }
  return map;
}
