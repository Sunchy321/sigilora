import { expect, test } from 'bun:test'
import { splitSymbolText } from '../app/utils/symbolText'

test('the playground only enables plain-text marks on request', () => {
  const marks = ['EX', 'ex', 'GX', 'TAG TEAM', 'V', 'VMAX', 'VSTAR', 'V-UNION', 'BREAK', 'LEGEND', 'LV.X', 'ACE SPEC']
  for (const text of marks) {
    expect(splitSymbolText(text)).toEqual([{ text }])
    expect(splitSymbolText(text, true)).toEqual([{ text, feature: 'dlig' }])
    expect(splitSymbolText(`{${text}}`, true)).toEqual([{ text: `{${text}}`, feature: 'liga' }])
  }
})

test('preserve card names, regular words, punctuation and energy inputs', () => {
  const text = 'Pikachu V-UNION ピカチュウV-UNION 皮卡丘ex Mewtwo-EX Victini Calyrex Pokédex V-create W {W}{W}[L]{C}'
  const parts = splitSymbolText(text, true)
  expect(parts.map(p => p.text).join('')).toBe(text)
  expect(parts.filter(p => p.feature === 'dlig').map(p => p.text)).toEqual(['V-UNION', 'V-UNION', 'ex', 'EX'])
  expect(parts.filter(p => p.feature === 'liga').map(p => p.text)).toEqual(['{W}', '{W}', '[L]', '{C}'])
})

test('star aliases require braces and plain symbols respect the dlig switch', () => {
  const text = 'Charizard☆ δ ダークライ◇ Jirachi◇ ☆◇ STAR PRISMSTAR VSTAR ★◆'
  expect(splitSymbolText(text)).toEqual([{ text }])
  const parts = splitSymbolText(text, true)
  expect(parts.map(p => p.text).join('')).toBe(text)
  expect(parts.filter(p => p.feature === 'dlig').map(p => p.text)).toEqual(['☆', '◇', '◇', '☆', '◇', 'VSTAR'])
  for (const enabled of [false, true]) {
    const tokens = ['{☆}', '{STAR}', '{◇}', '{PRISMSTAR}']
    expect(splitSymbolText(tokens.join(''), enabled)).toEqual(tokens.map(text => ({ text, feature: 'liga' })))
  }
})
