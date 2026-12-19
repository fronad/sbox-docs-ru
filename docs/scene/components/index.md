---
title: "Компоненты"
icon: "🧩"
created: 2023-11-14
updated: 2026-09-03
---
<!-- translation-status: complete -->

# Компоненты

Компонент добавляется к GameObject, чтобы обеспечить функциональность. Эта функциональность может быть самой разной.

Вы можете добавить компонент, который рендерит модель в позиции GameObject. Или добавить компонент, который создаёт физический объект в позиции GameObject.

Вы также можете создавать свои компоненты. Именно так программируются игры. Например, вы можете написать компонент, который двигает объект вперёд, пока удерживается клавиша Forward.


# Добавление компонентов

Чтобы добавить компонент к GameObject в редакторе, выберите GameObject и нажмите Add Component в инспекторе.

Чтобы добавить компонент к GameObject в коде

```csharp
// Создать
var modelRenderer = go.AddComponent<ModelRenderer>();

// Настроить
modelRenderer.Model = Model.Load( "models/dev/box.vmdl" );
modelRenderer.Tint = Color.Red;
```

Вы также можете использовать GetOrAddComponent, если хотите, чтобы компонент существовал, даже если его ещё нет.

```csharp
// Получить или создать
var modelRenderer = go.GetOrAddComponent<ModelRenderer>();

// Настроить
modelRenderer.Model = Model.Load( "models/dev/box.vmdl" );
modelRenderer.Tint = Color.Green;
```

# Запрос компонентов

Вы можете запрашивать компоненты у GameObject несколькими способами.

```csharp
// Получить несколько компонентов одного типа
var x = go.GetComponents<ModelRenderer>();

// Получить один компонент с GameObject
var x = go.GetComponent<ModelRenderer>();

// Получить один компонент с GameObject и его дочерних объектов
var x = go.GetComponentInChildren<ModelRenderer>();

// Получить все компоненты с GameObject и его дочерних объектов
var x = go.GetComponentsInChildren<ModelRenderer>();

// Получить все компоненты с предков GameObject и с него самого
var x = go.GetComponentsInParent<ModelRenderer>();

// Получить один компонент с предков GameObject и с него самого
var x = go.GetComponentInParent<ModelRenderer>();
```

# Специализированные запросы

Если хотите ещё более детально:

```csharp
// Получить отключённые компоненты у предков
var x = go.Components.Get<ModelRenderer>( FindMode.Disabled | FindMode.InAncestors );

// Получить все включённые компоненты у предков и у себя
var x = go.Components.GetAll<ModelRenderer>( FindMode.Enabled | FindMode.InAncestors | FindMode.InSelf );

// Получить все компоненты на GameObject
var x = go.Components.GetAll();
```

# Ссылки на компоненты

Вы можете получать ссылки на компоненты как переменные двумя основными способами.

```csharp
// Создаёт свойство в инспекторе; вы можете перетащить любой ModelRenderer со сцены, чтобы сослаться на него
[Property] ModelRenderer BodyRenderer { get; set; }

// Ссылается на первый ModelRenderer на том же GameObject, что и этот компонент, или создаёт его, если такого нет
[RequireComponent] ModelRenderer BodyRenderer { get; set; }
```


# Удаление компонентов

Чтобы удалить компонент с GameObject, вызовите Destroy(). Вы не можете использовать этот компонент повторно — на этом он уничтожен навсегда, и вам следует прекратить его использовать.

```csharp
var depthOfField = GetComponent<DepthOfField>();
depthOfField.Destroy();
```


# Удаление GameObject из компонента

`DestroyGameObject()` — просто и удобно. Также можно использовать `GameObject.Destroy()`, если хотите.
