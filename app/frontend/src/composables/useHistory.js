const KEY = 'babus_history'
const MAX = 10

function getHistory() {
  try { return JSON.parse(localStorage.getItem(KEY) ?? '[]') } catch { return [] }
}

function pushFiche(fiche) {
  const h = getHistory().filter(f => f.id !== fiche.id)
  h.unshift({ id: fiche.id, titre: fiche.titre, filetype: fiche.filetype })
  localStorage.setItem(KEY, JSON.stringify(h.slice(0, MAX)))
}

export function useHistory() {
  return { getHistory, pushFiche }
}
