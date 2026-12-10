# Gouvernance

Qui décide quoi.

## Équipe

| Rôle | Qui | Décide |
|---|---|---|
| Innov-Leads (M2) | Pablo, Jérémy, Adil, Khalid | le périmètre, les priorités, la répartition, les dépôts OpenInov |
| Innov-Member (B2) | Rayane | ses tâches, avec les Innov-Leads ; en stage du 14/12/2026 au 26/02/2027 |
| Scrum Master | Pablo | l'animation, le plan et ce dépôt |
| Coach EPSI | encadrant du sous-groupe | rien dans le dépôt : il lit le tableau de bord et donne son avis aux suivis |
| Agents | Claude Code, Codex… | rien : ils proposent, l'équipe valide (voir `AGENTS.md`) |

## Comment une décision se prend

1. La question s'écrit dans `[[decisions]]` de [`projet/plan.toml`](https://github.com/PabloCio/babus/blob/main/projet/plan.toml), statut `ouverte`. Elle apparaît sur le tableau de bord.
2. L'équipe tranche, en réunion ou par écrit. On note `statut = "tranchee"` et la décision en une phrase, avec sa date.
3. Si elle engage la suite (outil, architecture, périmètre), elle devient une ADR dans [decisions/](../decisions/README.md).

## Priorités

Le périmètre suit la méthode MoSCoW définie dans [SPEC.md](https://github.com/PabloCio/babus/blob/main/SPEC.md). Une tâche **Must** passe avant toute tâche **Should**. Après le gel, seules les corrections entrent.

## Fusion

Une pull request se fusionne quand la CI passe et qu'un autre membre l'a relue. Aucun agent ne fusionne.
