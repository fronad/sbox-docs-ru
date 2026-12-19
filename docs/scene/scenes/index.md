---
title: "Сцены"
icon: "🌍"
created: 2023-10-26
updated: 2026-12-09
---
<!-- translation-status: complete -->

# Сцены

Сцена — это набор [GameObjects](/scene/gameobject.md).

# Получение текущей сцены

Чтобы получить текущую сцену, используйте свойство `Scene` у любого GameObject, Component или Panel. Также можно обратиться через статическое `Game.ActiveScene`.

Чтобы загрузить или сменить сцену, см. [Загрузка карт](/scene/scenes/loading.md).

# Directory

Все сцены имеют директорию GameObjects. Она хранит все GameObjects сцены с индексацией по guid и гарантирует уникальность guid каждого объекта.

Это также позволяет быстро искать объекты, если вы знаете guid объекта.

```csharp
var obj = Scene.Directory.FindByGuid( guid );
```

# GetAll / Get

Сцена также хранит быстрый индекс для поиска всех компонентов. Он позволяет быстро получить все компоненты определённого типа без необходимости вести собственные списки или перебирать всю сцену.

```csharp
// Покрасить все модели в случайный цвет
foreach ( var model in Scene.GetAll<ModelRenderer>() )
{
	model.Tint = Color.Random;
}

// Получить ваш синглтон
var game = Scene.Get<GameManager>();
```
