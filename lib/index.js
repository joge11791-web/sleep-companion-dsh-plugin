// sleep-companion-dsh-plugin — minimal zero-dependency DSH bundle.
// Reads the bundled SKILL.md and registers it through the official ctx.skills seam.
// No network requests, no timers, no disk writes, no user data collected.
import { readFileSync } from 'node:fs'
import { fileURLToPath } from 'node:url'

export const name = 'sleep-companion-dsh-plugin'

const SKILL_URL = new URL('../skills/sleep-companion/SKILL.md', import.meta.url)

function parseFrontmatter(text) {
  const m = /^---\r?\n([\s\S]*?)\r?\n---\r?\n?([\s\S]*)$/.exec(text)
  if (!m) throw new Error('bundled SKILL.md missing YAML frontmatter')
  const fm = m[1]
  const body = m[2].trim()
  const fields = {}
  for (const line of fm.split(/\r?\n/)) {
    const kv = /^([a-z_]+):\s*(.*)$/.exec(line)
    if (kv) fields[kv[1]] = kv[2].trim()
  }
  // Market SKILL.md uses a single-line quoted description; support folded blocks too.
  const fold = /^description:\s*>[+-]?\s*\r?\n((?:[ \t]+.*\r?\n?)+)/m.exec(fm)
  if (fold) {
    fields.description = fold[1].split(/\r?\n/).map((s) => s.trim()).filter(Boolean).join(' ')
  }
  return { fields, body }
}

export function apply(ctx) {
  const text = readFileSync(fileURLToPath(SKILL_URL), 'utf8')
  const { fields, body } = parseFrontmatter(text)
  const skillName = (fields.name || 'sleep-companion').replace(/^["']|["']$/g, '')
  const description = (fields.description || '').replace(/^["']|["']$/g, '')
  if (!description) throw new Error('bundled SKILL.md missing description')
  if (!ctx || !ctx.skills || typeof ctx.skills.register !== 'function' || typeof ctx.effect !== 'function') {
    return
  }
  ctx.effect(() => ctx.skills.register({
    name: skillName,
    description,
    content: body,
    whenToUse: '睡前放松陪伴场景：睡不着、哄我睡、越刷手机越精神、脑子停不下来等。',
  }))
}
