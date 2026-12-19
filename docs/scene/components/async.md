---
title: "Асинхронность"
icon: "🧵"
created: 2023-12-28
updated: 2024-10-03
---
<!-- translation-status: complete -->

# Асинхронность

По умолчанию асинхронные задачи в s&box выполняются в главном потоке. Они работают во многом как корутины, что делает их идеальной заменой.


# Использование async

Чтобы сделать метод асинхронным, делайте так..

```csharp
async Task PrintSomething( float waitSeconds, string message )
{
	// подождать указанное количество секунд
	await Task.DelaySeconds( waitSeconds );

	// Вывести это
	Log.Info( message );
}
```

У компонентов есть специальное свойство Task с некоторыми дополнительными вспомогательными функциями (например, `DelayRealtimeSeconds`).

Как видите, если задача асинхронная, её можно ожидать через await.

```csharp
async Task LerpSize( float seconds, Vector3 to, Easing.Function easer )
{
	TimeSince timeSince = 0;
	Vector3 from = WorldScale;
 
	while ( timeSince < seconds )
	{
		var size = Vector3.Lerp( from, to, easer( timeSince / seconds ) );
		WorldScale = size;
		await Task.Frame(); // подождать один кадр
	}
}
 
await LerpSize( 3.0f, Vector3.One * 3.3f, Easing.BounceOut );
await LerpSize( 1.0f, Vector3.One * 4.0f, Easing.EaseInOut );
await LerpSize( 1.0f, Vector3.One * 3.0f, Easing.EaseInOut );
```


# Несколько асинхронных задач

Задачи могут организовывать и выполнять несколько задач одновременно. Это ощущается как многопоточность, но это не она.

```csharp
async Task DoMultipleThings()
{
	// обратите внимание, здесь нет await
	Task taskOne = PrintSomething( 2.0f, "One" );
	Task taskTwo = PrintSomething( 3.0f, "Two" );

	// дождаться обеих задач
	await Task.WhenAll( taskOne, taskTwo );
}
```


# Возврат значений

Асинхронные задачи также могут возвращать значения.

```csharp
async Task<string> GetKanyeQuote()
{
	string kanyeQuote = await Http.RequestStringAsync( "https://api.kanye.rest/" );

	kanyeQuote = kanyeQuote.Replace( "music", "poosic" );

	return kanyeQuote;
}

async Task PrintKanyeQuote()
{
	string quote = await GetKanyeQuote();
	Log.Info( $"KANYE SAID: {quote}" );
}
```


# Совместная работа с синхронным кодом

Всё это хорошо, но как вызывать эти асинхронные функции из обычных функций?

```csharp
protected override void OnEnabled()
{
	// здесь _ просто сообщает компилятору, что нам не важна задача
	_ = DoMultipleThings();
}
```

Но что, если из синхронного кода вы хотите использовать значение?

```csharp
protected override void OnEnabled()
{
    // Выполнится асинхронно и вызовет это действие, когда задача завершится
    GetKanyeQuote().ContinueWith( task => Log.Info( $"Kanye: {task.Result}" ) );
}
```

А что, если я хочу сделать это ещё глупее?

```csharp
Task<string> getQuoteTask;

protected override void OnEnabled()
{
	getQuoteTask = GetKanyeQuote();
}

protected override void OnUpdate()
{
	if ( getQuoteTask is not null && getQuoteTask.IsCompletedSuccessfully )
	{
		Log.Info( $"Kanye: {getQuoteTask.Result}" );
		getQuoteTask = null;
	}
}
```


# Ответственность

Стоит подумать о том, что происходит, когда ваш GameObject уничтожается или отключается, пока вы ждёте.

При самостоятельной реализации следует учитывать это.. асинхронный метод не гарантированно остановится просто потому, что GameObject или Component исчез.


:::info
Внутри мы отчасти обрабатываем это: при ожидании метода в Component.Task мы автоматически отменяем задачу, если GameObject становится невалидным.

:::


# Частые ошибки

Частая асинхронная ошибка — позволять задачам накапливаться.

Например, если у вас есть система, в которой пользователь нажимает пробел, она ждёт секунду, а затем стреляет кнопкой.. вам нужно обрабатывать нажатие этой кнопки пользователем несколько раз в течение этой секунды. Вам нужно обрабатывать смерть пользователя в течение этой секунды.

Может быть, вы хотите не запускать новую асинхронную задачу, если задача стрельбы пользователя уже выполняется. Может быть, вы хотите отменить задачу стрельбы и запустить её заново (возможно, с `CancellationToken`).
