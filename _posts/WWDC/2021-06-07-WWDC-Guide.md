---
title: "[WWDC] 시리즈 안내"
writer: Harold
date: 2021-06-07 11:00:00 +0900
last_modified_at: 2026-12-11 08:17:57 +0900
categories: [WWDC, Guide]
tags: [Swift, WWDC]

toc: true
toc_sticky: true
published: true
---

> 이 글은 WWDC 시리즈가 어떻게 쓰이는지 Claude Code 로 정리한 안내 글이다. 시리즈의 맨 앞에 오도록 날짜를 가장 이른 세션의 하루 전으로 두었다.
{: .prompt-info }

---

## 이 시리즈가 하는 일

WWDC 세션을 세션 하나에 글 하나로 정리한다. 핵심만 추린 요약이 아니라 세션 전체를 빠짐없이 옮긴다. 나중에 영상을 다시 틀지 않고 글만 읽어도 세션 내용을 다시 이해할 수 있는 것이 기준이다.

그래서 글 하나가 길다. 20분짜리 세션도 500줄을 넘는다. 발표자가 slide 한 장에서 한 말, demo 에서 누른 버튼, 화면에 잠깐 지나간 code 까지 순서대로 적기 때문이다. 훑어볼 글이 아니라 필요할 때 찾아와서 그 부분을 읽는 글로 썼다.

---

## 글을 만드는 방법

글은 Claude Code 가 쓰고 내가 읽고 고친다. 재료는 세 가지다.

- transcript: 세션 page 에 실린 문장별 대본이다. 번역해서 붙여 넣지 않고, 내용을 이해한 뒤 설명하는 글로 다시 쓴다
- 영상 화면: slide 와 demo 장면을 영상에서 잘라 넣는다. 그림마다 아래에 무엇을 보여 주는 장면인지 적는다
- code: 세션 page 의 snippet 과 화면에 보인 code 다

code 는 그대로 싣지 않는다. 세션의 snippet 은 조각이라 보조 type 이 빠져 있고, 녹화한 뒤에 API 가 바뀌어 지금의 SDK 와 맞지 않는 경우도 잦다. 그래서 빠진 부분을 채워 실제로 build 하거나 type check 를 통과시킨 것만 글에 싣는다. 세션의 code 와 달라진 곳은 그 code 바로 아래에 무엇을 왜 고쳤는지 적는다.

글 맨 위의 안내문에는 그 글의 code 를 어디까지 돌렸는지가 한 문장으로 적혀 있다. `swift build` 까지인지, type check 까지인지, `swift test` 로 실행했는지가 글마다 다르다.

---

## 다루는 세션과 순서

WWDC26 의 세션은 138개다. 전부 쓰지는 않고, iOS 개발에 얼마나 바로 쓰이는지로 나눠 가까운 것부터 쓴다.

| 순서 | 묶음 | 내용 |
| --- | --- | --- |
| 1 | iOS 개발 전반 | Swift, SwiftUI, UIKit, Xcode, SwiftData, Swift Testing, Instruments, Accessibility, design 원칙 |
| 2 | Concurrency 계보 | WWDC21 부터 WWDC25 까지의 Swift Concurrency 세션 여섯 개 |
| 3 | SwiftData 계보 | WWDC23 부터 WWDC25 까지의 SwiftData 세션 아홉 개와 Core Data 세션 하나 |
| 4 | Foundation Models 계보 | WWDC25 의 Foundation Models 세션 네 개 |
| 5 | Swift Testing | WWDC24 의 Swift Testing 세션 두 개 |
| 6 | Observation 과 SwiftUI 데이터 흐름 | WWDC20 과 WWDC23 의 세션 두 개 |
| 7 | SwiftUI 원리 | WWDC21 부터 WWDC25 까지의 SwiftUI 원리 세션 여덟 개 |
| 8 | App Intents 계보 | WWDC22 부터 WWDC25 까지의 App Intents 세션 열 개 |
| 9 | HealthKit workout | WWDC21 부터 WWDC25 까지의 workout 세션 네 개 |
| 10 | Core Bluetooth | WWDC19 부터 WWDC24 까지의 Bluetooth 세션 네 개 |
| 11 | iOS 앱에서 쓰는 framework | App Intents, Foundation Models, HealthKit, Live Activities, In-App Purchase, Wallet, CarPlay 등 |
| 12 | 관심사와 거리가 먼 것 | Games, Metal, RealityKit 등 |

visionOS 전용, macOS 전용, Safari 와 WebKit, tvOS 세션과 Keynote 는 쓰지 않는다.

---

### Concurrency 계보를 따로 둔 이유

이전 연도의 세션은 통째로 정리하지 않는다. 다만 Swift 6 의 concurrency 는 WWDC26 의 세션만 읽어서는 왜 그렇게 됐는지 알기 어렵다. async/await 가 처음 나온 2021년부터 순서대로 읽어야 actor, `Sendable`, strict concurrency 검사가 어떤 문제를 풀려고 나왔는지 이어진다. 그래서 이 주제는 연도를 거슬러 올라가 여섯 세션을 골랐다.

- [[WWDC21] Meet async/await in Swift](https://haroldfromk.github.io/posts/WWDC21-10132/)
- [[WWDC21] Protect mutable state with Swift actors](https://haroldfromk.github.io/posts/WWDC21-10133/)
- [[WWDC21] Swift concurrency: Behind the scenes](https://haroldfromk.github.io/posts/WWDC21-10254/)
- [[WWDC22] Eliminate data races using Swift Concurrency](https://haroldfromk.github.io/posts/WWDC22-110351/)
- [[WWDC24] Migrate your app to Swift 6](https://haroldfromk.github.io/posts/WWDC24-10169/)
- [[WWDC25] Embracing Swift concurrency](https://haroldfromk.github.io/posts/WWDC25-268/)

이 여섯 편의 code 는 세션이 나온 해의 도구가 아니라 지금의 Xcode 27.0 (Swift 6.4) 으로 확인했다. 당시 화면의 error 문구와 지금 compiler 가 내는 문구가 다른 곳은 지금 것을 적었다.

---

### SwiftData 계보를 따로 둔 이유

WWDC26 의 SwiftData 글 두 편 ([What's new in SwiftData](https://haroldfromk.github.io/posts/WWDC26-274/), [Code-along: Add persistence with SwiftData](https://haroldfromk.github.io/posts/WWDC26-275/)) 은 `@Model`, container 와 context, schema migration, history 를 이미 아는 것으로 두고 시작한다. 그 바탕이 된 세션을 SwiftData 가 처음 나온 2023년부터 순서대로 읽는다. 같은 해 안에서는 공개일이 아니라 앞 세션을 알아야 뒤 세션이 읽히는 순서로 놓았다.

- [[WWDC23] Meet SwiftData](https://haroldfromk.github.io/posts/WWDC23-10187/)
- [[WWDC23] Build an app with SwiftData](https://haroldfromk.github.io/posts/WWDC23-10154/)
- [[WWDC23] Model your schema with SwiftData](https://haroldfromk.github.io/posts/WWDC23-10195/)
- [[WWDC23] Dive deeper into SwiftData](https://haroldfromk.github.io/posts/WWDC23-10196/)
- [[WWDC23] What's new in Core Data](https://haroldfromk.github.io/posts/WWDC23-10186/)
- [[WWDC23] Migrate to SwiftData](https://haroldfromk.github.io/posts/WWDC23-10189/)
- [[WWDC24] What's new in SwiftData](https://haroldfromk.github.io/posts/WWDC24-10137/)
- [[WWDC24] Create a custom data store with SwiftData](https://haroldfromk.github.io/posts/WWDC24-10138/)
- [[WWDC24] Track model changes with SwiftData history](https://haroldfromk.github.io/posts/WWDC24-10075/)
- [[WWDC25] SwiftData: Dive into inheritance and schema migration](https://haroldfromk.github.io/posts/WWDC25-291/)

Core Data 세션이 하나 들어 있는 것은 SwiftData 가 Core Data 의 저장 방식 위에 서 있어서다. composite attribute 와 staged migration 을 Core Data 쪽에서 먼저 보고 나면 Core Data 앱을 SwiftData 로 옮기는 다음 세션이 읽힌다.

이 열 편도 세션 화면의 code 를 지금의 Xcode 27.0 (Swift 6.4) 으로 다시 compile 하고, 되는 것은 실행해서 나온 출력을 실었다. 세션의 code 가 지금은 그대로 build 되지 않는 곳은 고친 모양과 함께 적었다.

---

### Foundation Models 계보를 따로 둔 이유

WWDC26 의 Foundation Models 글 네 편 ([What's new in the Foundation Models framework](https://haroldfromk.github.io/posts/WWDC26-241/), [Build agentic app experiences with the Foundation Models framework](https://haroldfromk.github.io/posts/WWDC26-242/), [What's new in image understanding](https://haroldfromk.github.io/posts/WWDC26-237/), [LLM search using Core Spotlight](https://haroldfromk.github.io/posts/WWDC26-246/)) 은 `LanguageModelSession`, `@Generable`, tool calling, guardrail 을 이미 아는 것으로 두고 시작한다. 이 framework 가 처음 나온 2025년의 세션 넷을 전체 소개, session 과 tool 의 속, 앱에 붙이는 과정, prompt 와 안전의 순서로 읽는다.

- [[WWDC25] Meet the Foundation Models framework](https://haroldfromk.github.io/posts/WWDC25-286/)
- [[WWDC25] Deep dive into the Foundation Models framework](https://haroldfromk.github.io/posts/WWDC25-301/)
- [[WWDC25] Code-along: Bring on-device AI to your app using the Foundation Models framework](https://haroldfromk.github.io/posts/WWDC25-259/)
- [[WWDC25] Explore prompt design & safety for on-device foundation models](https://haroldfromk.github.io/posts/WWDC25-248/)

이 네 편은 세션의 code 를 지금의 Xcode 27.0 (Swift 6.4) 으로 compile 하고 Mac 의 on-device model 로 실행해 받은 응답을 실었다. 한 해 사이에 이름이 바뀐 API 가 많아서 (`ToolOutput` 이 없어지고 error 가 `LanguageModelError` 로 옮겨 간 것 등) 세션의 code 가 지금 내는 error 와 고친 모양을 함께 적었다.

---

### Swift Testing 을 따로 둔 이유

WWDC26 의 [Migrate to Swift Testing](https://haroldfromk.github.io/posts/WWDC26-267/) 은 XCTest 로 쓴 test 를 옮기는 방법을 말하면서 `@Test`, `#expect`, trait, suite 를 이미 아는 것으로 둔다. Swift Testing 이 처음 나온 2024년의 세션 둘을 소개, 심화의 순서로 먼저 정리했다.

- [[WWDC24] Meet Swift Testing](https://haroldfromk.github.io/posts/WWDC24-10179/)
- [[WWDC24] Go further with Swift Testing](https://haroldfromk.github.io/posts/WWDC24-10195/)

이 두 편은 세션의 snippet 을 Swift package 로 옮겨 지금의 Xcode 27.0 (Swift 6.4) 에서 `swift test` 로 돌리고 그 출력을 실었다. 세션은 Xcode 화면으로 결과를 보여 주기 때문에, 같은 test 가 command line 에서는 어떤 줄로 찍히는지와 snippet 을 그대로 옮기면 compile 되지 않는 곳을 함께 적었다.

---

### Observation 을 따로 둔 이유

SwiftData 계보의 `@Model` 은 Observation 위에 올라가 있고, WWDC26 의 [What's new in SwiftUI](https://haroldfromk.github.io/posts/WWDC26-269/) 도 `@Observable` 을 이미 아는 것으로 둔다. `@Observable` 이 무엇을 바꿨는지는 그 앞 세대인 `ObservableObject` 를 알아야 보여서, 2020년의 세션과 2023년의 세션을 그 순서로 정리했다.

- [[WWDC20] Data Essentials in SwiftUI](https://haroldfromk.github.io/posts/WWDC20-10040/)
- [[WWDC23] Discover Observation in SwiftUI](https://haroldfromk.github.io/posts/WWDC23-10149/)

이 두 편은 세션의 snippet 을 Swift package 로 옮겨 지금의 Xcode 27.0 (Swift 6.4) 에서 build 했고, 알림이 몇 번 가는지를 화면 없이 command line 실험으로 세어 그 출력을 실었다. `ObservableObject` 는 `@Published` property 가 바뀌면 object 전체에 알림이 한 번 가고, `@Observable` 은 읽은 property 가 바뀔 때만 알림이 간다는 차이가 두 글의 숫자에서 이어진다.

---

### SwiftUI 원리를 따로 둔 이유

WWDC26 의 [What's new in SwiftUI](https://haroldfromk.github.io/posts/WWDC26-269/) 는 그해에 더해진 것을 말하고, view 가 언제 같은 view 로 남는지, layout 과 animation 이 어떤 순서로 계산되는지, 무엇이 바뀌면 `body` 가 다시 불리는지는 이미 아는 것으로 둔다. 이 원리는 해마다 바뀌지 않아서 2021년부터 2025년까지의 세션 여덟 개에 흩어져 있다. identity, layout, animation, 성능, 전체 지도, container, Instruments, concurrency 의 순서로 정리했다.

- [[WWDC21] Demystify SwiftUI](https://haroldfromk.github.io/posts/WWDC21-10022/)
- [[WWDC22] Compose custom layouts with SwiftUI](https://haroldfromk.github.io/posts/WWDC22-10056/)
- [[WWDC23] Explore SwiftUI animation](https://haroldfromk.github.io/posts/WWDC23-10156/)
- [[WWDC23] Demystify SwiftUI performance](https://haroldfromk.github.io/posts/WWDC23-10160/)
- [[WWDC24] SwiftUI essentials](https://haroldfromk.github.io/posts/WWDC24-10150/)
- [[WWDC24] Demystify SwiftUI containers](https://haroldfromk.github.io/posts/WWDC24-10146/)
- [[WWDC25] Optimize SwiftUI performance with Instruments](https://haroldfromk.github.io/posts/WWDC25-306/)
- [[WWDC25] Explore concurrency in SwiftUI](https://haroldfromk.github.io/posts/WWDC25-266/)

이 여덟 편은 세션의 snippet 을 Swift package 로 옮겨 지금의 Xcode 27.0 (Swift 6.4) 에서 build 했고, view 의 type, layout 이 주고받는 크기, animation 의 중간값처럼 화면 없이 셀 수 있는 것을 command line 실험으로 찍어 그 출력을 실었다. 처음 읽는다면 전체를 훑는 SwiftUI essentials 를 먼저 읽고 Demystify SwiftUI 로 돌아오는 순서도 괜찮다.

---

### App Intents 를 따로 둔 이유

WWDC26 의 [App Schema 글](https://haroldfromk.github.io/posts/WWDC26-240/) 은 intent, entity, query 가 무엇이고 App Shortcut 이 어떻게 Siri 와 Spotlight 에 나타나는지를 이미 아는 것으로 두고 시작한다. App Intents 는 2022년에 나온 뒤 해마다 조금씩 더해진 framework 라, 처음 나온 해의 세션부터 2025년까지 열 개를 공개 순서대로 따로 썼다.

- [[WWDC22] Dive into App Intents](https://haroldfromk.github.io/posts/WWDC22-10032/)
- [[WWDC22] Implement App Shortcuts with App Intents](https://haroldfromk.github.io/posts/WWDC22-10170/)
- [[WWDC23] Spotlight your app with App Shortcuts](https://haroldfromk.github.io/posts/WWDC23-10102/)
- [[WWDC23] Explore enhancements to App Intents](https://haroldfromk.github.io/posts/WWDC23-10103/)
- [[WWDC24] Bring your app’s core features to users with App Intents](https://haroldfromk.github.io/posts/WWDC24-10210/)
- [[WWDC24] Bring your app to Siri](https://haroldfromk.github.io/posts/WWDC24-10133/)
- [[WWDC24] What’s new in App Intents](https://haroldfromk.github.io/posts/WWDC24-10134/)
- [[WWDC25] Get to know App Intents](https://haroldfromk.github.io/posts/WWDC25-244/)
- [[WWDC25] Explore new advances in App Intents](https://haroldfromk.github.io/posts/WWDC25-275/)
- [[WWDC25] Develop for Shortcuts and Spotlight with App Intents](https://haroldfromk.github.io/posts/WWDC25-260/)

이 열 편은 세션의 snippet 을 Swift package 로 옮겨 지금의 Xcode 27.0 (Swift 6.4) 에서 build 했고, 그사이 이름이 바뀌거나 deprecated 된 API 는 compiler 의 오류와 경고 원문과 함께 적었다. intent 의 `perform()` 과 query 처럼 화면 없이 부를 수 있는 것은 command line 에서 직접 불러 그 출력을 실었다. 처음 읽는다면 한 앱으로 전체를 훑는 Get to know App Intents 를 먼저 읽고 Dive into App Intents 로 돌아오는 순서도 좋다.

---

### HealthKit workout 을 따로 둔 이유

운동 기록 앱은 `HKWorkoutSession` 과 `HKLiveWorkoutBuilder` 두 class 위에 선다. 이 둘은 Apple Watch 에서 시작해 2023년에 iPhone 으로 mirroring 되고, 2025년에는 iPhone 과 iPad 에서 직접 돌게 되었다. 그 흐름을 따라가도록 workout 세션 네 개를 공개 순서대로 따로 썼다.

- [[WWDC21] Build a workout app for Apple Watch](https://haroldfromk.github.io/posts/WWDC21-10009/)
- [[WWDC23] Build custom workouts with WorkoutKit](https://haroldfromk.github.io/posts/WWDC23-10016/)
- [[WWDC23] Build a multi-device workout app](https://haroldfromk.github.io/posts/WWDC23-10023/)
- [[WWDC25] Track workouts with HealthKit on iOS and iPadOS](https://haroldfromk.github.io/posts/WWDC25-322/)

이 네 편은 세션의 code 를 지금의 watchOS 27 과 iOS 27 SDK 로 compile 했고, 그사이 deprecated 되거나 Swift 6 mode 에서 막히는 곳은 compiler 의 오류와 경고 원문과 함께 적었다. 단위 계산이나 workout 구성처럼 기기 없이 돌릴 수 있는 것은 command line 에서 돌려 그 출력을 실었다. Build a workout app for Apple Watch 가 나머지 세 편의 바탕이라 먼저 읽는 편이 좋다.

---

### Core Bluetooth 를 따로 둔 이유

BLE 기기를 직접 만들어 iPhone 과 Apple Watch 앱에 붙이려면 Core Bluetooth 가 연결을 어떻게 다루는지와 기기 쪽이 광고를 어떻게 내야 하는지를 같이 알아야 한다. 그 두 가지를 다루는 세션 네 개를 공개 순서대로 따로 썼다.

- [[WWDC19] What's New in Core Bluetooth](https://haroldfromk.github.io/posts/WWDC19-901/)
- [[WWDC21] Connect Bluetooth devices to Apple Watch](https://haroldfromk.github.io/posts/WWDC21-10005/)
- [[WWDC22] Get timely alerts from Bluetooth devices on watchOS](https://haroldfromk.github.io/posts/WWDC22-10135/)
- [[WWDC24] Meet AccessorySetupKit](https://haroldfromk.github.io/posts/WWDC24-10203/)

이 네 편은 세션의 code 를 지금의 iOS 27 과 watchOS 27 SDK 로 compile 했고, 그사이 deprecated 되거나 Swift 6 mode 에서 막히는 곳은 compiler 의 오류와 경고 원문과 함께 적었다. UUID 와 광고 data 를 다루는 부분은 command line 에서 돌려 그 출력을 실었다. 글마다 끝에 ESP32 같은 기기를 만들 때 가져갈 점을 따로 모았다.

---

## 글 하나의 구성

모든 글이 같은 틀을 따른다. 처음 보는 글이어도 어디에 무엇이 있는지 알 수 있다.

| 섹션 | 내용 |
| --- | --- |
| 세션 정보 | 세션 link, 길이, 공개일, 발표자, code 의 유무 |
| 한 줄 요약 | 세션이 말하는 것을 두세 문장으로 |
| 세션의 구성 | 세션이 진행되는 순서를 표로 |
| 본문 | 세션의 순서를 따라가는 여러 섹션. 처음 나오는 개념은 `무엇이란?` 소제목으로 먼저 설명한다 |
| 세션의 마무리 | 발표자가 끝에서 정리한 것과 권한 다음 세션 |
| 정리 | 내가 기억해 둘 것과 내 프로젝트에 가져갈 점 |
| 관련 글, 참고자료 | 이 시리즈의 다른 글과 Apple 문서 |

기술 용어는 번역하지 않고 영어 그대로 쓴다. code 에 처음 나온 API 는 그 code 아래에 소제목을 두고 설명하며 Apple 문서로 link 를 건다.

---

## 날짜와 분류

글의 날짜는 쓴 날이 아니라 세션이 공개된 날이다. WWDC26 의 글은 전부 2026-06-08 이고, WWDC21 의 글은 2021년 6월에 있다. 실제로 쓴 날은 글 제목 아래의 수정일에 나온다.

분류는 WWDC 아래에 연도별로 나뉜다. WWDC21, WWDC22, WWDC24, WWDC25, WWDC26 이 있다. 제목은 `[WWDC26] 세션의 원래 제목` 꼴이라 세션 이름으로 찾을 수 있다.
