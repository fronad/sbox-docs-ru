---
title: "Метаданные сцены"
icon: "📋"
created: 2024-11-08
updated: 2024-11-08
---
<!-- translation-status: complete -->

# Метаданные сцены

Вы можете реализовать интерфейс `ISceneMetadata` в любом компоненте, данные которого хотите сохранить в метаданные. Метаданные — это данные, доступные без загрузки сцены или клонирования префаба
(доступ через `SceneFile` или `PrefabFile`)

## Пример компонента

```csharp
public class MySceneInfo : Component, ISceneMetadata
{
	[Property] public string Title { get; set; }
    [Property] public string Group { get; set; }
    [Property, TextArea] public string Description { get; set; }
    [Property] public int Difficulty { get; set; } = 1;

	public Dictionary<string, string> GetMetadata()
	{
        // Здесь можно хранить любые данные, сериализуемые в строку
		return new Dictionary<string, string>
        {
          { "Title", Title },
          { "Group", Group },
          { "Description", Description },
          { "Difficulty", Difficulty.ToString() }
        };
	}
}
```

Этот компонент имеет свойства `Title`, `Group` и `Description`, которые включаются в возвращаемый словарь.

Если теперь сохранить сцену или префаб, содержащие этот компонент, эта информация будет сериализована в файл.

## Чтение метаданных сцены

Теперь мы можем вызывать `GetMetadata(key, fallback)` на любом SceneFile, так что давайте создадим простой UI, который перечисляет все наши сцены по Title и Group, показывая Description при наведении:

```markup
@foreach( var group in ResourceLibrary.GetAll<SceneFile>().GroupBy( x => x.GetMetadata( "Group", "None" ) ) )
{
    <div class="group">
        <h1>@group.Key</h1>
        <div class="scenes">
            @foreach( var scene in group )
            {
                <div Tooltip=@( scene.GetMetadata("Description") )>@( scene.GetMetadata( "Title" ) )</div>
            }
        </div>
    </div>
}
```


![](./images/this-is-done-identically-to-scenefiles-if-we-had-an-enemyi.png)

## Чтение метаданных префабов

Это делается так же, как для SceneFile. Если бы у нас был компонент `ISceneMetadata` «EnemyInfo» со значениями `Difficulty` и `SpawnWeight`, мы также могли бы заспавнить любой PrefabFile для текущей сложности в зависимости от его веса (больший вес — больше шанс спавна)

```csharp
void SpawnEnemy( Vector3 position, int difficulty )
{
    var allEnemies = ResourceLibrary.GetAll<PrefabFile>().Where( x => int.Parse( x.GetMetadata( "Difficulty", "0" ) ) <= difficulty );
    float totalChance = allEnemies.Sum( x => float.Parse( x.GetMetadata( "SpawnWeight", "0" ) ) );
    float randomChance = Random.Shared.Float( 0, totalChance );
    float runningChance = 0f;
    foreach( var enemy in allEnemies )
    {
        runningChance += float.Parse( enemy.GetMetadata( "SpawnWeight", "0" ) );
        if( randomChance <= runningChance )
        {
            var prefab = SceneUtility.GetPrefabScene( enemy );
            prefab.Clone( position );
            break;
        }
    }
}
```
