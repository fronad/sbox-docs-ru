---
title: "Интерфейсы компонентов"
icon: "🧸"
created: 2024-03-10
updated: 2026-01-11
---
<!-- translation-status: complete -->

# Интерфейсы компонентов

Есть различные интерфейсы, которые можно назначить компонентам для определённых целей.


# ExecuteInEditor

Компонент, помеченный `ExecuteInEditor`, также будет выполнять эти методы в режиме редактирования:

* [OnAwake](/scene/components/component-methods.md#onawake)
* [OnEnabled](/scene/components/component-methods.md#onenabled)
* [OnDisabled](/scene/components/component-methods.md#ondisabled)
* [OnUpdate](/scene/components/component-methods.md#onupdate)
* [OnFixedUpdate](/scene/components/component-methods.md#onfixedupdate)


### Пример кода

```csharp
public sealed class ExecuteInEditorSample : Component, Component.ExecuteInEditor
{
	protected override void OnEnabled()
	{
		base.OnEnabled();

		if ( Game.IsEditor )
		{
			Log.Error( "OnEnabled is also executed in editor" );
		}
	}
}
```



---


# ICollisionListener

Компонент с этим интерфейсом может реагировать на физические столкновения.



| Метод | Описание |
|--------|-------------|
| `OnCollisionStart` | Вызывается, когда этот коллайдер/Rigidbody начинает касаться другого коллайдера. |
| `OnCollisionUpdate` | Вызывается один раз за шаг физики для каждого затрагиваемого коллайдера, пока столкновение активно. Спящие контакты не отправляют обновления — используйте `Collider.Touching` для отслеживания покоящихся контактов. |
| `OnCollisionStop` | Вызывается, когда этот коллайдер/Rigidbody перестаёт касаться другого коллайдера. |


### Пример кода

```csharp
public sealed class CollisionListenerSample : Component, Component.ICollisionListener
{
	public void OnCollisionStart( Collision other )
	{
		Log.Error( "Collision started with: " + other.Other.GameObject );
	}

	public void OnCollisionUpdate( Collision other )
	{
		Log.Error( "Collision continued with: " + other.Other.GameObject );
	}

	public void OnCollisionStop( CollisionStop other )
	{
		Log.Error( "Collision stopped with: " + other.Other.GameObject );
	}
}
```



---


# ITriggerListener

Компонент с этим интерфейсом может реагировать на взаимодействия с триггерами.



| Метод | Описание |
|--------|-------------|
| `OnTriggerEnter` | Вызывается, когда коллайдер входит в триггер. |
| `OnTriggerExit` | Вызывается, когда коллайдер перестаёт касаться триггера. |


### Пример кода

```csharp
public sealed class TriggerListenerSample : Component, Component.ITriggerListener
{
	public void OnTriggerEnter( Collider other )
	{
		Log.Error( "Trigger entered with: " + other.GameObject );
	}

	public void OnTriggerExit( Collider other )
	{
		Log.Error( "Trigger exited with: " + other.GameObject );
	}
}
```



---


# IDamageable

Вспомогательный интерфейс для пометки компонентов, которым можно нанести урон.



| Метод | Описание |
|--------|-------------|
| `OnDamage` | Метод, который вы вызываете при нанесении урона чему-либо, помеченному IDamageable |


### Пример кода

```csharp
public sealed class SampleDamageable : Component, Component.IDamageable
{
	public void OnDamage( in DamageInfo damage )
	{
		Log.Error( $"I got damaged for {damage.Damage} by {damage.Attacker}" );
	}
}
```

```csharp
public sealed class ClickToDamage : Component
{
	protected override void OnUpdate()
	{
		base.OnUpdate();

		if ( Input.Pressed( "attack1" ) )
		{
			var ray = Components.Get<CameraComponent>().ScreenPixelToRay( Mouse.Position );
			var trace = Scene.Trace.Ray( ray, 5000f ).Run();
			if ( trace.Hit )
			{
				var damageable = trace.GameObject.Components.Get<IDamageable>();

				if ( damageable != null )
				{
					damageable.OnDamage( new DamageInfo()
					{
						Damage = 12,
						Attacker = GameObject,
						Position = trace.HitPosition,
					} );
				}
			}
		}
	}
}
```



---


# INetworkListener

Компонент с этим интерфейсом может реагировать на [📆 Сетевые события](/networking/network-events.md#inetworklistener).


# INetworkSpawn

Компонент с этим интерфейсом может реагировать на [📆 Сетевые события](/networking/network-events.md#inetworkspawn)
