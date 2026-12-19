---
title: "IGameObjectNetworkEvents"
icon: "🚪"
created: 2024-10-01
updated: 2024-10-01
---
<!-- translation-status: complete -->

# IGameObjectNetworkEvents

Позволяет компонентам GameObject прослушивать изменения состояния владения.


```csharp
public interface IGameObjectNetworkEvents : ISceneEvent<IGameObjectNetworkEvents>
{
	/// <summary>
	/// Вызывается при смене владельца сетевого GameObject
	/// </summary>
	void NetworkOwnerChanged( Connection newOwner, Connection previousOwner ) { }

	/// <summary>
	/// Мы стали контроллером этого объекта, мы больше не прокси
	/// </summary>
	void StartControl() { }

	/// <summary>
	/// Этот объект стал прокси, управляемым кем-то другим
	/// </summary>
	void StopControl() { }
}
```



:::success
Это событие адресовано только одному GameObject — тому, который изменяется.

:::
