---
title: "GameObjectSystem"
icon: "⚙️"
created: 2023-12-01
updated: 2026-02-06
---
<!-- translation-status: complete -->

# GameObjectSystem

Сцена может содержать системы, которым нужно работать в определённые моменты кадра.

Например, одна из таких систем — `SceneAnimationSystem`, которая находит все компоненты `SkinnedModelRenderer` и вычисляет все их анимации параллельно. Это быстрее, чем делать это в Update(), и позволяет избежать странных проблем с порядком. Она даёт нам единую точку в кадре, где мы точно знаем, что все позиции костей актуальны.

# Реализация

Чтобы создать свою систему, просто определите новый класс, наследующий `GameObjectSystem`.

```csharp
public class MyGameSystem : GameObjectSystem
{
	public MyGameSystem( Scene scene ) : base( scene )
	{
		Listen( Stage.PhysicsStep, 10, DoSomething, "DoingSomething" );
	}

	void DoSomething()
	{
		Log.Info( "Did something!" );
  
        var allThings = Scene.GetAllComponents<MyThing>();
        
        // сделать что-то со всеми этими вещами
	}
}
```

Когда сцена создаётся, копия каждой определённой `GameObjectSystem` создаётся и добавляется в неё; больше ничего делать не нужно.

# Доступ

Вы можете получить доступ к GameObjectSystem несколькими способами. Один из них — использовать `Scene.Get<MyGameSystem>()`

Вы также можете унаследоваться от `GameObjectSystem<T>`, что добавляет статическое свойство `Current` в вашу систему.

```csharp
public class MyGameSystem : GameObjectSystem<MyGameSystem>
{
  	public MyGameSystem( Scene scene ) : base( scene )
	{
	}
 
    public void MyMethod()
    {
        Log.Info( "Hello, World!" );
    }
}
```

Затем их можно использовать так…

```csharp
MyGameSystem.Current.MyMethod();
```

# Этапы и порядок

Этапы привязаны к определённым событиям. Например, этап `PhysicsStep` вызывается при тике физики во время `FixedUpdate`.

Порядок определяет, где вызывать ваш метод во время этого события. -1 вызовет его раньше, +1 — позже. Вы сами определяете системы, так что упорядочивать их приемлемым для вас образом — ваше дело.

# Конфигурация

У GameObjectSystems есть два способа конфигурации. Их можно настроить глобально или редактировать для каждой сцены отдельно.

В Project Settings нажмите Systems, и вы сможете настроить их там.


:::info
Любое свойство, помеченное \[Property\], можно настроить в настройках проекта и оно сохраняется.

:::
