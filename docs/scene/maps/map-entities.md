---
title: "Сущности карты"
icon: "🏗️"
created: 2026-04-11
updated: 2026-09-03
---
<!-- translation-status: complete -->

# Сущности карты

При загрузке карты её встроенные сущности преобразуются в GameObjects как дочерние объекты GameObject компонента `MapInstance`. Следующие типы сущностей обрабатываются автоматически:

| Тип сущности | Что создаётся |
|---|---|
| `info_player_start` | Компонент `SpawnPoint` |
| `prop_dynamic` / `prop_animated` | Компонент `Prop` (статический) |
| `prop_physics` | Компонент `Prop` (сетевой) |
| `func_brush` | `ModelRenderer` + опциональный `ModelCollider` |
| `env_sky` | 2D Skybox |
| `skybox_reference` | 3D Skybox (`MapSkybox3D`) |
| `env_gradient_fog` | Компонент `GradientFog` |
| `env_cubemap_fog` | Компонент `CubemapFog` |
| `env_cubemap` / `env_cubemap_box` | Компонент `EnvmapProbe` |
| `env_volumetric_fog_volume` | Компонент `VolumetricFogVolume` |
| `env_volumetric_fog_controller` | Компонент `VolumetricFogController` |
| `env_combined_light_probe_volume` | Компонент `EnvmapProbe` + `MapObjectComponent` |
| `snd_soundscape` | `SoundscapeTrigger` (сфера) |
| `snd_soundscape_box` | `SoundscapeTrigger` (коробка) |
| `light_environment` / `light_directional` | Компонент `DirectionalLight` |
| `light_spot` | Компонент `SpotLight` |
| `light_omni` | Компонент `PointLight` |

Любой тип сущности, не указанный выше (включая rect-, capsule- и ortho-свет), получит `MapObjectComponent`, который напрямую управляет его объектами сцены.


# Пользовательская обработка сущностей

Вы можете создать свой подкласс `MapInstance` и переопределить `OnCreateObject`, чтобы обрабатывать пользовательские типы сущностей или изменить способ создания встроенных типов. Этот метод вызывается для каждой сущности после выполнения встроенной обработки выше.

```csharp
public class MyMapInstance : MapInstance
{
    protected override void OnCreateObject( GameObject go, MapLoader.ObjectEntry kv )
    {
        if ( kv.TypeName == "my_custom_entity" )
        {
            var myComponent = go.Components.Create<MyComponent>();
            myComponent.Health = kv.GetValue<float>( "health", 100 );
            myComponent.SpawnDelay = kv.GetValue<float>( "spawn_delay", 0 );
        }
    }
}
```


# ObjectEntry

Структура `ObjectEntry` даёт доступ ко всем данным «ключ-значение» сущности из Hammer.

```csharp
kv.TypeName      // Имя класса сущности, например "prop_physics"
kv.TargetName    // Target name сущности
kv.ParentName    // Имя родителя сущности
kv.Position      // Мировая позиция
kv.Angles        // Углы поворота
kv.Transform     // Полный transform (позиция, поворот, масштаб)
kv.Tags          // Теги, заданные в Hammer
```

Вы можете читать типизированные значения, строки и ссылки на ресурсы из пар ключ-значение сущности.

```csharp
// Получить типизированное значение со значением по умолчанию
float health = kv.GetValue<float>( "health", 100 );
Color color = kv.GetValue<Color>( "rendercolor", Color.White );

// Получить строковое значение
string message = kv.GetString( "message" );

// Получить ссылку на ресурс
Model model = kv.GetResource<Model>( "model" );
Material mat = kv.GetResource<Material>( "material" );
```

# Родительские связи сущностей

Сущности карты, у которых в Hammer задан `parentname`, будут привязаны к GameObject соответствующей сущности. При загрузке сущности сортируются так, чтобы родители создавались раньше своих детей.
