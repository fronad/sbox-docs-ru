---
title: "События"
icon: "🛜"
created: 2024-09-23
updated: 2025-06-15
---
<!-- translation-status: complete -->

# События

Вы можете транслировать события и подписываться на них в своей сцене с помощью интерфейсов.

Эти события не отправляются по сети. Они отправляются **активным** компонентам и GameObjectSystems вашей сцены.

# Интерфейс события

Класс события — это просто обычный интерфейс. Больше ничего делать не нужно.

```csharp
public interface IPlayerEvent
{
	void OnSpawned( Player player );
}
```

```csharp
// Запустить событие, сообщающее всем, что playerThatSpawned появился
Scene.RunEvent<IPlayerEvent>( x => x.OnSpawned( playerThatSpawned ) );
```


Однако вы можете унаследоваться от `ISceneEvent<T>`. Это даёт немного более приятный синтаксис. Внутри это просто вызов `Scene.RunEvent` для активной сцены.

```csharp
public interface IPlayerEvent : ISceneEvent<IPlayerEvent>
{
	void OnSpawned( Player player );
}
```

```csharp
IPlayerEvent.Post( x => x.OnSpawned( playerThatSpawned ) );
```

Также можно отправлять события конкретным GameObjects с помощью `PostToGameObject` вместо всех объектов сцены.

```csharp
IPlayerEvent.PostToGameObject( player.GameObject, x => x.OnSpawned( player ) );
```


Если в вашем интерфейсе события много событий и вы не хотите реализовывать их все, вы можете определить реализации по умолчанию.

```csharp
public interface IPlayerEvent : ISceneEvent<IPlayerEvent>
{
	void OnSpawned( Player player ) { }

	void OnJump( Player player ) { }
	void OnLand( Player player, float distance, Vector3 velocity ) { }
	void OnTakeDamage( Player player, float damage ) { }
	void OnDied( Player player ) { }
	void OnWeaponAdded( Player player, BaseCombatWeapon weapon ) { }
	void OnWeaponDropped( Player player, BaseCombatWeapon weapon ) { }

	void OnCameraMove( Player player, ref Angles angles ) { }
	void OnCameraSetup( Player player, CameraComponent camera ) { }
	void OnCameraPostSetup( Player player, CameraComponent camera ) { }
}
```

# Трансляция

Scene.RunEvent — точка входа для трансляции события. Это не ограничивается интерфейсами.. вот несколько интересных вещей, которые можно сделать.

```csharp
// покрасить все SkinnedModelRenderer в красный
Scene.RunEvent<SkinnedModelRenderer>( x => x.Tint = Color.Red );

// позволить всем слушателям изменить значение
float damage = 100.0f;
Scene.RunEvent<IPlayerDamageMesser>( x => x.ModifyDamage( player, damageinfo, ref damage ) );

// собрать значения
List<Vector3> damagePoints = new ();
Scene.RunEvent<IDamageProvider>( x => x.GetDamagePoint( damagePoints ) );
```

# Прослушивание

Чтобы слушать, просто реализуйте нужный интерфейс. Это может быть созданный вами интерфейс или один из встроенных классов событий.


```csharp
// Компонент с интерфейсом ISceneLoadingEvents,
// для прослушивания событий загрузки сцены.
public class MyComponent : Component, ISceneLoadingEvents
{
	void ISceneLoadingEvents.AfterLoad( Scene scene )
	{
		// Вызывается после загрузки сцены
	}
}
```


```csharp
//
// Компонент-оружие камеры, который слушает IPlayerEvent.
//
public class CameraWeapon : BaseCombatWeapon, IPlayerEvent
{
	void IPlayerEvent.OnCameraMove( Player player, ref Angles angles )
	{
        // Если нажата правая кнопка мыши, не даём им двигать вид движением мыши,
        // потому что мы собираемся приближать и отдалять вид правой кнопкой мыши.
        if ( Input.Down( "attack2" ) )
		{
			angles = default;
		}
	}
}
```



:::warning
Эти события пока недоступны на Panels.

:::
