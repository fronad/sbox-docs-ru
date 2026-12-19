---
title: "Player Controller"
icon: "🏃‍♀️"
created: 2024-10-30
updated: 2026-10-23
---
<!-- translation-status: complete -->

# Player Controller

Компонент PlayerController — это контроллер игрока от первого и третьего лица.

Он создан простым и удобным в использовании. Вы должны иметь возможность добавить его в сцену и уже через несколько секунд бегать по ней — без программирования.

## На физической основе

В своей основе это специальный RigidBody. Он существует в физической системе. У него те же свойства, что и у обычного RigidBody — например, скорость и масса, — но мы делаем некоторые дополнительные вещи, чтобы он был более управляемым.

## Ввод

У него встроенный ввод. Владелец GameObject может управлять им с помощью мыши, клавиатуры или геймпада.

Если вы не используете встроенный Input Controller, то можете управлять им в `OnFixedUpdate`, изменяя его `EyeAngles` и `WishVelocity`.


:::info
Функция ввода необязательна. Щёлкните правой кнопкой по вкладке input, чтобы отключить её.

:::

## Камера

У него встроенный контроллер камеры. Это камера от третьего и первого лица, которую можно переключать, настроив кнопку переключения.


:::info
Функция камеры необязательна. Щёлкните правой кнопкой по вкладке camera, чтобы отключить её.

:::


## Аниматор

У него встроенный аниматор. Он анимирует модели с AnimGraph, совместимым с параметрами анимации персонажа Human. Кнопка **Create Body Renderer** использует модель Human по умолчанию, `models/citizen_human/human.vmdl`.


:::info
Функция аниматора необязательна. Щёлкните правой кнопкой по вкладке animator, чтобы отключить её.

:::


## События

При использовании встроенных компонентов PlayerController отправляет события своему GameObject. Вы можете слушать их, реализовав `PlayerController.IEvents` на соседнем Component. Они позволят изменять ввод угла обзора, настраивать камеру после её создания и реагировать на события вроде приземления.


```csharp
	/// <summary>
	/// События от PlayerController
	/// </summary>
	public interface IEvents : ISceneEvent<IEvents>
	{
		/// <summary>
		/// Наши углы обзора меняются. Позволяет изменить чувствительность или полностью остановить их.
		/// </summary>
		void OnEyeAngles( ref Angles angles ) { }

		/// <summary>
		/// Вызывается после того, как мы настроили камеру
		/// </summary>
		[Obsolete( "Implement ICameraModifier instead - it runs in the camera's ordered modifier chain, after the player's view (order 0)." )]
		void PostCameraSetup( CameraComponent cam ) { }

		/// <summary>
		/// Игрок только что прыгнул
		/// </summary>
		void OnJumped() { }

		/// <summary>
		/// Игрок приземлился на землю после падения на эту дистанцию.
		/// </summary>
		void OnLanded( float distance, Vector3 impactVelocity ) { }

		/// <summary>
		/// Используется системой Using для поиска компонентов, с которыми можно взаимодействовать.
		/// По умолчанию мы можем взаимодействовать только с компонентами IPressable.
		/// Верните компонент, если мы можем его использовать, иначе верните null.
		/// </summary>
		Component GetUsableComponent( GameObject go ) { return default; }

		/// <summary>
		/// Мы начали что-то использовать (нажата кнопка использования)
		/// </summary>
		void StartPressing( Component target ) { }

		/// <summary>
		/// Мы перестали что-то использовать
		/// </summary>
		void StopPressing( Component target ) { }

		/// <summary>
		/// Мы нажали USE, но это ничего не дало
		/// </summary>
		void FailPressing() { }

		/// <summary>
		/// У нас есть шанс что-то сделать перед обработкой ввода
		/// </summary>
		void PreInput() { }

	}
```
