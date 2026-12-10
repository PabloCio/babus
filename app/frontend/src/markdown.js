// Rendu Markdown enrichi pour les fiches BABUS :
//  - callouts façon Obsidian :  > [!tip] Titre …
//  - diagrammes Mermaid via les blocs ```mermaid
//  - sortie assainie par DOMPurify (le contenu vient d'uploads utilisateurs).
import { marked } from 'marked'
import DOMPurify from 'dompurify'

const CALLOUT_ICONS = {
  info: 'ℹ️', note: '📝', tip: '💡', success: '✅', check: '✅',
  question: '❓', faq: '❓', warning: '⚠️', caution: '⚠️',
  danger: '🔥', bug: '🐞', example: '🧪', important: '⭐',
  abstract: '🧠', summary: '🧠', quote: '❝', key: '🔑',
}

// ── Extension callout (niveau bloc) ───────────────────────────────────────────
const calloutExtension = {
  name: 'callout',
  level: 'block',
  start(src) {
    const i = src.indexOf('> [!')
    return i < 0 ? undefined : i
  },
  tokenizer(src) {
    const m = /^> \[!(\w+)\]([^\n]*)\n?((?:>[^\n]*(?:\n|$))*)/.exec(src)
    if (!m) return
    const [raw, type, title, bodyRaw] = m
    const body = bodyRaw.replace(/^> ?/gm, '')
    return {
      type: 'callout',
      raw,
      calloutType: type.toLowerCase(),
      title: (title || '').trim(),
      tokens: this.lexer.blockTokens(body),
    }
  },
  renderer(token) {
    const t = token.calloutType
    const icon = CALLOUT_ICONS[t] || '📌'
    const title = token.title || (t.charAt(0).toUpperCase() + t.slice(1))
    const body = this.parser.parse(token.tokens)
    return `<div class="callout callout-${t}">`
      + `<p class="callout-title">${icon} ${title}</p>`
      + `<div class="callout-body">${body}</div></div>`
  },
}

// ── Blocs ```mermaid → <div class="mermaid"> (rendu côté composant) ───────────
const renderer = {
  code(code, infostring) {
    const lang = (infostring || '').trim().split(/\s+/)[0].toLowerCase()
    if (lang === 'mermaid') {
      return `<div class="mermaid">${code}</div>`
    }
    return false // laisse le rendu par défaut pour les autres langages
  },
}

marked.use({ extensions: [calloutExtension] })
marked.use({ renderer })

export function renderMarkdown(src) {
  const html = marked.parse(src || '')
  return DOMPurify.sanitize(html, { ADD_TAGS: ['div', 'span'], ADD_ATTR: ['class'] })
}
