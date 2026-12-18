---
title: "Ваш первый проект"
icon: "🚀"
created: 2026-04-09
updated: 2026-12-15
---
<!-- translation-status: complete -->

# Ваш первый проект

Заставьте куб прыгать при нажатии кнопки. Вы используете физический объект из стартовой сцены и добавите один компонент C#.

## Создание игры

Откройте [редактор s&box](/getting-started/installation.md), выберите **New Project** и укажите **Game - Empty**. Дайте игре название, выберите расположение и нажмите **Create**.

![Game - Empty, выбранный в окне создания проекта](./images/creating-a-project.png)

Откройте `scenes/minimal.scene` в Asset Browser, если он ещё не открыт. Выберите **Cube** в Hierarchy и посмотрите на его компоненты в Inspector.

- **Model Renderer** отрисовывает куб.
- **Collider - Box** задаёт ему форму столкновения.
- **Rigid Body** позволяет на него действовать гравитации.

## Заставьте куб прыгать

Создайте `JumpingCube.cs` в папке `Code` вашего проекта и сохраните следующий код.

```csharp
using Sandbox;

public sealed class JumpingCube : Component
{
    protected override void OnUpdate()
    {
        if ( !Input.Pressed( "Jump" ) )
            return;

        var body = GameObject.GetComponent<Rigidbody>();
        if ( body.IsValid() )
            body.ApplyImpulse( Vector3.Up * body.Mass * 250f );
    }
}
```

Снова выберите **Cube**, нажмите **Add Component** и найдите **Jumping Cube**. Добавьте его и сохраните сцену.

## Проверьте

Нажмите **Play**, щёлкните внутри окна игры и нажмите **Jump** (по умолчанию — Space). Куб должен подпрыгнуть и упасть обратно на плоскость. Каждое нажатие даёт ему новый импульс, даже в воздухе.

`OnUpdate` выполняется каждый кадр. [Input.Pressed](/gameplay/input/index.md) возвращает true один раз за нажатие. Умножение импульса на массу тела даёт тяжёлым и лёгким кубам одинаковое изменение скорости.

Пока игра запущена, измените `250f` на `350f` и сохраните файл. Дайте кубу приземлиться, затем снова нажмите Jump. Он должен подпрыгнуть выше. Это [hotloading](/code/advanced-topics/hotloading.md).

Затем [изучите сцену](/getting-started/explore-engine.md) и попробуйте применить компонент к другому объекту.
