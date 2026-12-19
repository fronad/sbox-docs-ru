---
title: "Версионирование компонентов"
icon: "🔢"
created: 2024-01-09
updated: 2024-11-07
---
<!-- translation-status: complete -->

# Версионирование компонентов

Вы можете определять апгрейдеры для компонентов. Это полезно при внесении критических изменений в компонент, например переименования свойств или новых структур данных.

Пример апгрейдера компонента показан ниже:

```csharp
public sealed class MyComponent : Component
{
    // [Property] public string StringProperty { get; set; }
    // [Property] public string NewStringProperty { get; set; }
	[Property] public string[] StringPropertyArray { get; set; }

	public override int ComponentVersion => 2;
 
 	/// <summary>
	/// Определяет первое обновление для MyComponent: удаляет StringProperty и заменяет его на NewStringProperty.
	/// </summary>
	/// <param name="json"></param>
	[JsonUpgrader( typeof( MyComponent ), 1 )]
	private static void StringPropertyUpgrader( JsonObject json )
	{
		if ( !json.TryGetPropertyValue( "StringProperty", out var oldNode ) )
			return;

		json.Remove( "StringProperty" );
		json["NewStringProperty"] = (string)oldNode;
	}
 
 	/// <summary>
	/// Определяет второе обновление для MyComponent: удаляет NewStringProperty и заменяет его массивом строк StringPropertyArray.
	/// </summary>
	/// <param name="json"></param>
	[JsonUpgrader( typeof( MyComponent ), 2 )]
	private static void StringPropertyIntoArray( JsonObject json )
	{
		if ( !json.TryGetPropertyValue( "NewStringProperty", out var oldNode ) )
			return;

		// Удаляет NewStringProperty
		json.Remove( "NewStringProperty" );

		// Создаёт объект JsonArray, в который мы поместим наше старое свойство.
		var jsonArray = new JsonArray
		{
			(string)oldNode
		};

		json["StringPropertyArray"] = jsonArray;
	}
}
```


У вашего компонента есть свойство `ComponentVersion`, по умолчанию равное 0. Не забудьте установить его на новейшую версию, когда добавляете апгрейдер:

```csharp
public sealed class MyComponent : Component
{
	public override int ComponentVersion => 2;
}
```


Апгрейды выстраиваются в цепочку, поэтому если вы отстали на несколько версий, будут выполнены все пропущенные обновления.
