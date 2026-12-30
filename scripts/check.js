// 本地契约自检：node scripts/check.js
import assert from 'node:assert/strict'
import { readFileSync, existsSync } from 'node:fs'
import { fileURLToPath } from 'node:url'

const root = fileURLToPath(new URL('..', import.meta.url))
const read = (p) => readFileSync(new URL(p, import.meta.url), 'utf8')

const pkg = JSON.parse(read('../package.json'))
assert.equal(pkg.dsh.bundle.patch, './cordis.patch.yml', 'package.json 必须声明 dsh.bundle.patch')
const patchRel = '../' + pkg.dsh.bundle.patch.replace(/^\.\//, '')
assert.ok(existsSync(new URL(patchRel, import.meta.url)), 'patch 文件不存在')
assert.ok(pkg.keywords.includes('dsh-plugin'), 'keywords 缺 dsh-plugin')

const patch = read('../cordis.patch.yml')
const id = /id:\s*(\S+)/.exec(patch)?.[1]
const name = /name:\s*(\S+)/.exec(patch)?.[1]
assert.equal(id, 'sleep-companion-dsh-plugin', 'patch id 与源码导出 name 不一致')
assert.equal(name, pkg.name, 'patch name 与 package.json name 不一致')

const mod = await import('../lib/index.js')
assert.equal(mod.name, id, 'lib/index.js 导出 name 与 patch id 不一致')
assert.equal(typeof mod.apply, 'function', 'lib/index.js 必须导出 apply')

const skill = read('../skills/sleep-companion/SKILL.md')
const version = /^version:\s*"?([0-9]+\.[0-9]+\.[0-9]+)"?/m.exec(skill)?.[1]
assert.equal(version, pkg.version, 'Skill 版本与 Bundle 版本不一致')

let registered = null
let disposed = false
let registeredDisposer = null
const ctx = {
  effect(fn) {
    const disposer = fn()
    assert.equal(typeof disposer, 'function', 'ctx.skills.register 应返回 disposer')
    registeredDisposer = disposer
    return disposer
  },
  skills: {
    register(skillDef) {
      assert.equal(typeof skillDef.name, 'string')
      assert.ok(skillDef.description.length > 20, 'description 不能为空')
      assert.ok(skillDef.content.includes('产品定位'), 'SKILL.md 正文未正确解析')
      registered = skillDef
      return () => { disposed = true }
    },
  },
}
mod.apply(ctx)
assert.ok(registered, 'apply(ctx) 未注册技能')
assert.equal(registered.name, 'sleep-companion')
registeredDisposer()
assert.equal(disposed, true, '卸载时 disposer 应生效')

// 无 skills 服务的宿主应安静降级，不抛错
mod.apply({ effect: (fn) => fn() })

console.log(`ok: Bundle 契约自检通过（${pkg.name}@${pkg.version}，注册技能 ${registered.name}，disposer 可撤销）`)
