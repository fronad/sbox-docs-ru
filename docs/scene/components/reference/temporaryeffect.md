---
title: "TemporaryEffect"
icon: "💨"
created: 2025-04-04
updated: 2025-04-04
---
<!-- translation-status: complete -->

# TemporaryEffect

Этот компонент обычно добавляется к префабам, содержащим ParticleEffects и Sounds. Он автоматически удаляет GameObject после того, как все частицы исчезли и звуки закончились.


Он использует [ITemporaryEffect](/scene/components/component-interfaces/itemporaryeffect.md), чтобы проверить, завершены ли все дочерние эффекты. Когда они завершены, он удаляет сам себя. Вы можете реализовать интерфейс [ITemporaryEffect](/scene/components/component-interfaces/itemporaryeffect.md) на своих собственных компонентах, чтобы они стали совместимы.
