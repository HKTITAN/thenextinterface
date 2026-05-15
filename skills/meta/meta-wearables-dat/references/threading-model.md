---
name: meta-wearables-dat-threading-model
summary: Where DAT work runs — Kotlin coroutines on Android, Combine + async/await on iOS — and how not to block the UI thread.
metadata:
  internal: true
---

# Threading model

## Concept

DAT's APIs are asynchronous: streams emit on background work, state changes flow through publishers, permission prompts suspend. Your code has to know which scope to call on, which scope work returns on, and what's safe to do on the main thread. Mistakes here cause "the camera preview freezes" reports that have nothing to do with the camera.

## How Meta provides it

### Android — coroutines + Flow

The SDK is built on Kotlin coroutines. Patterns from the docs:

```kotlin
class MyActivity : AppCompatActivity() {
  override fun onCreate(savedInstanceState: Bundle?) {
    super.onCreate(savedInstanceState)
    Wearables.initialize(this)

    lifecycleScope.launch {
      Wearables.registrationState.collect { state -> /* on Main by default */ }
    }

    lifecycleScope.launch(Dispatchers.IO) {
      // heavy work
    }
  }
}
```

Rules:

- Collect Flows on `lifecycleScope` or `viewLifecycleOwner.lifecycleScope` so the collection is cancelled with the screen.
- Default dispatcher is `Dispatchers.Main` for UI; switch to `Dispatchers.IO` for CPU-bound or blocking work.
- Frames arrive on a background dispatcher — you must hop to Main before touching views.

### iOS — Combine + async/await

```swift
import Combine

class MyViewModel: ObservableObject {
  private var cancellables = Set<AnyCancellable>()

  func bind() {
    wearables.registrationStateStream()
      .receive(on: DispatchQueue.main)
      .sink { [weak self] state in /* update UI */ }
      .store(in: &cancellables)
  }

  func startStream() {
    Task {
      do {
        let stream = try await session.addStream(configuration: config)
        // ...
      } catch { /* handle */ }
    }
  }
}
```

Rules:

- Publishers default to the queue of the producer. Use `.receive(on: DispatchQueue.main)` before sinking into UI.
- Async tasks created with `Task { ... }` inherit MainActor unless you specify otherwise. For background work, use `Task.detached { }` or annotate as nonisolated.
- Hold cancellables in a `Set<AnyCancellable>` on your view model. Don't lose the reference.

### Main-thread budget

Frame delivery happens at 24-30 fps. If your main thread spends >16-33 ms per frame on work, you'll drop frames. Two practical floors:

- Decode / preprocess frames off the main thread. Push only display-ready output to UI.
- Don't run ML inference on the main thread. Even fast models can blow the budget.

### Background-state behaviour

When your app backgrounds:

- Android: collection is paused (with `repeatOnLifecycle`); resumes on foreground.
- iOS: tasks may suspend; reconnect on `scenePhase == .active`.

DAT itself doesn't auto-pause sessions when the app backgrounds — the session continues until you explicitly stop it. Battery cost on the glasses continues. Decide whether to stop on background.

## The transferable pattern

Reactive wearable SDKs uniformly assume modern async runtimes — coroutines / Flow on Android, Combine / async-await on iOS. Three rules transfer across vendors:

1. **Bind to a lifecycle.** Long-running collection without a scope leaks.
2. **Switch threads explicitly when crossing UI boundaries.** No "the runtime will figure it out."
3. **Account for backgrounding.** Different platforms behave differently; document yours.

## Apply to your app

- Are you collecting Flows on `lifecycleScope` (or equivalent), not `GlobalScope`? `GlobalScope` leaks.
- Are you decoding video frames off the main thread before rendering?
- What happens to a running stream when your app backgrounds? Have you decided?

## See also

[[session-lifecycle]] · [[camera-streaming]] · [[error-handling]]
