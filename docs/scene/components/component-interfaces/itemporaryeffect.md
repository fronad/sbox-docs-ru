---
title: "ITemporaryEffect"
icon: "auto_awesome"
created: 2024-11-07
updated: 2025-04-04
---
<!-- translation-status: complete -->

# ITemporaryEffect

Интерфейс Component.ITemporaryEffect используется для компонента, который подходит к концу.


```csharp
	public interface ITemporaryEffect
	{
		// Должен возвращать true, если эффект активен визуально
		bool IsActive { get; }

		// Сообщает целевому объекту, что мы хотим его завершить. Если он зациклен, то
		// он должен остановиться сейчас и перейти в состояние, в котором он в итоге завершится.
		void DisableLooping() { }
	}
```


Он реализован в ParticleEffect и ParticleEmitter и возвращает true, пока они испускают частицы и имеют ещё живые частицы. Также он реализован в SoundPoint и возвращает true, пока звук воспроизводится.


Предполагаемое использование этого интерфейса — позволить вам общим образом проверять временный GameObject на предмет того, закончил ли он быть полезным. Именно так работает компонент TemporaryEffect.
