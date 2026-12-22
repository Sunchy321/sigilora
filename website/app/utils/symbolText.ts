import pokemonSymbols from '../data/pokemon-symbols.json'

// The playground knows mark spellings from the packaged brace inputs. Keep
// ordinary Latin words intact, while allowing a mark beside CJK text.
const marks = pokemonSymbols
  .filter(s => s.category === 'mark')
  .map(s => s.ligature[0]!.slice(1, -1).replace(/[.*+?^${}()|[\]\\]/g, '\\$&'))
  .sort((a, b) => b.length - a.length)
const explicit = /\{[^}]+\}|\[[^\]]+\]/g
const withMarks = new RegExp(
  explicit.source + String.raw`|(?<![\p{Script=Latin}\p{M}\d_])(?<mark>${marks.join('|')})(?![\p{Script=Latin}\p{M}\d_-])`,
  'gu',
)

export function splitSymbolText(text: string, pokemonDlig = false) {
  const parts: { text: string; feature?: 'liga' | 'dlig' }[] = []
  let start = 0
  for (const match of text.matchAll(pokemonDlig && marks.length ? withMarks : explicit)) {
    if (start < match.index) parts.push({ text: text.slice(start, match.index) })
    parts.push({ text: match[0], feature: match.groups?.mark ? 'dlig' : 'liga' })
    start = match.index + match[0].length
  }
  if (start < text.length) parts.push({ text: text.slice(start) })
  return parts
}
