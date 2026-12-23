---
name: bash-heredoc-long-truncation
description: "Sur ce poste Windows, un heredoc Bash de plusieurs centaines de lignes échoue (« unexpected EOF while looking for matching quote ») ; utiliser Write pour les fichiers longs"
type: feedback
---

Un `cat > fichier <<'EOF'` de ~400 lignes (script Python + HTML/JS embarqué) a échoué avec
`unexpected EOF while looking for matching ''` dans l'outil Bash (Git Bash sous Windows),
alors que des heredocs de 30–60 lignes avec apostrophes passent sans problème.

**Why:** la commande semble tronquée au-delà d'une certaine longueur avant d'atteindre bash.
**How to apply:** pour les fichiers longs (> ~100 lignes), utiliser l'outil Write directement,
même en mode auto ; garder les heredocs Bash pour les scripts courts.
