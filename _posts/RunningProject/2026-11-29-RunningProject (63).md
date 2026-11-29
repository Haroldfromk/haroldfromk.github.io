---
title: RunWay 1.5 진단 로그로 좀비 세션 원인 좁히기
writer: Harold
date: 2026-11-29 12:30:00 +0900
categories: [RunWay, SwiftUI]
tags: [SwiftUI, HealthKit, WatchConnectivity, SwiftData, watchOS]

toc: true
toc_sticky: true
published: true
---

> RunWay 1.1 부터는 Claude Code 와 함께 만든다. 코드와 글의 문장은 거기서 나오고, 방향을 정하고 실기기에서 확인해 틀린 걸 찾아오는 건 직접 한다. 그래도 과정을 글로 남기는 건 업데이트를 AI 에게 맡기고 끝내지 않으려는 것이다. 거기서 배울 점을 찾아 적어 두고 나중에 공부하려고 한다.
{: .prompt-info }

1.5 에 넣은 "진단 로그 보내기"로 처음 받은 파일은 내 기기의 것이었다. 아이폰에서 러닝을 시작하고, 도중에 아이폰 앱을 강제종료했다가 다시 켠 다음 워치에서 끝냈다. 그런데 5분이 지나도 아이폰 다이나믹 아일랜드에 운동 표시(하트와 러너 아이콘)가 남아 있었다. "RunWay 1.4.1 좀비 세션 결함 보고서"에서 다룬 그 증상이다.

로그를 한 번 훑고 메모를 만들었다. 가설 둘, 근거가 되는 로그 줄, 따로 확인할 것 다섯 가지가 들어 있었다. 그런데 하루 뒤 같은 로그를 처음부터 다시 읽었더니 메모의 판단 여럿이 틀려 있었다. 로그가 거짓말을 한 것은 아니다. 찍히지 않은 줄을 "일어나지 않았다"로 읽은 자리가 문제였다.

메모의 판단을 로그 줄, 코드, 건강 앱 기록 세 가지에 하나씩 대어 본 결과다.

---

## 하루 동안의 러닝 다섯 번

로그에는 그날 한 러닝 다섯 번이 들어 있다. 모두 아이폰에서 시작했다.

| 시작 | 끝낸 쪽 | 특이한 점 |
|---|---|---|
| 13:33 | 워치 | 없음 |
| 13:59 | 워치 | 끝낸 뒤 아이폰에 운동 표시가 남음 |
| 17:23 | 워치 | 아이폰에 "워치 데이터 없음" 경고가 세 번 |
| 17:26 | 아이폰 | 없음. 22분을 뛴 유일한 러닝 |
| 17:49 | 워치 | 로그 끝에 워치의 마무리 줄이 없음 |

로그의 시각은 UTC 라서 본문의 시각보다 9시간 이르다. 13:59 러닝은 로그에서 04:59 다.

---

### 좀비 세션이란?

운동 세션(`HKWorkoutSession`)은 "지금 운동 중"이라고 시스템에 걸어 두는 표시다. 이 표시가 걸려 있는 동안 시스템은 앱을 백그라운드에서도 살려 두고 센서 값을 모은다. 도서관 자리에 올려 둔 가방과 비슷하다. 가방이 있는 동안 그 자리는 내 것이고, 치우는 일(`end()`)은 올려 둔 사람이 해야 한다.

좀비 세션은 가방 주인이 사라진 자리다. 앱이 `end()` 를 부르지 못하고 죽으면 세션은 시스템에 남고, 새로 뜬 앱은 그런 세션이 있는지 모른다. 다이나믹 아일랜드의 운동 표시는 그 가방이 아직 놓여 있다는 뜻이다.

로그에는 세션 상태가 숫자로 찍힌다. 이 글에 나오는 값은 넷이다.

| 숫자 | 상태 | 뜻 |
|---|---|---|
| 1 | notStarted | 만들기만 하고 시작 전 |
| 2 | running | 운동 중 |
| 6 | stopped | 운동은 멈췄고 마감 전 |
| 3 | ended | 끝남 |

정상으로 끝난 세션은 2, 6, 3 순서로 지나간다.

---

## 메모가 세운 두 가설

메모는 13:59 러닝에 남은 세션의 원인을 둘로 봤다.

| 가설 | 내용 |
|---|---|
| A | 워치가 아이폰으로 미러링을 걸면 아이폰에 세션이 하나 더 생긴다. 그 세션이 아이폰 자기 세션의 참조를 덮어써서, 끝낼 때 엉뚱한 쪽만 정리된다 |
| B | 강제종료 전 러닝의 세션이 시스템에 남아 있었고, 다시 뜬 앱이 그걸 모른 채 새 러닝을 시작했다 |

메모는 A 쪽에 무게를 뒀다. 13:33 러닝은 워치 로그에 `mirror.start.skipped`(미러링 건너뜀)가 찍혔고 세션이 남지 않았는데, 13:59 러닝은 `mirror.start.ok` 가 찍혔고 세션이 남았기 때문이다. 두 러닝의 차이가 미러링 하나로 보였다.

A 는 코드에서 바로 지워졌다. 미러링 세션을 받으려면 아이폰이 수신 handler 를 등록해야 하는데, 그 코드는 10월에 지웠다. 아이폰에는 미러링 세션이 들어올 문이 없으니 덮어쓸 것도 없다. 로그도 같은 말을 한다. 아이폰의 `workout.start` 줄은 다섯 번 모두 `기존세션=없음` 이다.

남은 것은 B 인데, B 도 메모가 적은 순서와는 달랐다.

---

## 끝나지 않은 러닝을 다음 실행 때 알아내는 표시

강제종료는 로그에 남지 않는다. 시스템이 프로세스를 그 자리에서 죽이므로 앱은 "죽는다"는 줄을 쓸 틈이 없다. 그래서 1.5 에는 죽는 순간이 아니라 다음에 켜지는 순간에 알아내는 장치를 넣어 뒀다.

방법은 출근부와 같다. 러닝을 시작할 때 이름을 적고, 제대로 끝나면 지운다. 앱이 켜질 때 지워지지 않은 이름이 있으면 지난 러닝은 끝나지 못한 것이다.

```swift
// RunWay/Debug/RunInProgressMarker.swift
nonisolated enum RunInProgressMarker {

    struct Mark: Codable, Equatable {
        let runSessionID: String
        let startedAt: Date
        var startOrigin: String
        var runningMode: String
        var lastAliveAt: Date
    }

    static let key = "runInProgressMarker"

    /// 마지막으로 살아 있던 시각을 이 간격마다 새로 적는다.
    static let beatInterval: TimeInterval = 30

    static func current(in defaults: UserDefaults = .standard) -> Mark? {
        guard let data = defaults.data(forKey: key) else { return nil }
        return try? JSONDecoder().decode(Mark.self, from: data)
    }

    static func begin(_ mark: Mark, in defaults: UserDefaults = .standard) {
        write(mark, in: defaults)
    }

    static func beat(now: Date, startOrigin: String, runningMode: String, in defaults: UserDefaults = .standard) {
        guard var mark = current(in: defaults),
              now.timeIntervalSince(mark.lastAliveAt) >= beatInterval else { return }
        mark.lastAliveAt = now
        mark.startOrigin = startOrigin
        mark.runningMode = runningMode
        write(mark, in: defaults)
    }

    static func clear(in defaults: UserDefaults = .standard) {
        defaults.removeObject(forKey: key)
    }

    private static func write(_ mark: Mark, in defaults: UserDefaults) {
        guard let data = try? JSONEncoder().encode(mark) else { return }
        defaults.set(data, forKey: key)
    }
}
```

#### UserDefaults와 Codable로 표시 적고 지우기

1. [`UserDefaults`](https://developer.apple.com/documentation/foundation/userdefaults){:target="_blank"}는 앱마다 하나씩 있는 작은 저장 칸이다. 앱이 죽어도 값이 남아서, 죽기 전의 앱이 다음 앱에게 쪽지를 남기는 데 쓸 수 있다.
2. [`Codable`](https://developer.apple.com/documentation/swift/codable){:target="_blank"}을 붙인 `Mark` 는 [`JSONEncoder`](https://developer.apple.com/documentation/foundation/jsonencoder){:target="_blank"}의 `encode(_:)` 로 `Data` 가 되고, [`set(_:forKey:)`](https://developer.apple.com/documentation/foundation/userdefaults/set%28%5F:forkey:%29-8ab6d){:target="_blank"}가 그 `Data` 를 `key` 이름으로 저장한다.
3. 읽을 때는 [`data(forKey:)`](https://developer.apple.com/documentation/foundation/userdefaults/data%28forkey:%29){:target="_blank"}로 꺼낸다. 저장된 적이 없으면 nil 이다. 꺼낸 `Data` 는 [`JSONDecoder`](https://developer.apple.com/documentation/foundation/jsondecoder){:target="_blank"}의 `decode(_:from:)` 이 다시 `Mark` 로 만든다.
4. [`removeObject(forKey:)`](https://developer.apple.com/documentation/foundation/userdefaults/removeobject%28forkey:%29){:target="_blank"}가 표시를 지운다. 러닝이 정상으로 끝나 상태를 비울 때 부른다.

`beat` 는 러닝 중에 "아직 살아 있다"를 30초마다 새로 적는다. 매초 쓰지 않으려고 `beatInterval` 로 막았다. 이 30초가 뒤에서 로그를 잘못 읽게 만든다.

앱이 켜질 때는 이렇게 읽는다.

```swift
// RunWay/RunWayApp.swift
private static func logLaunch(in context: ModelContext) {
    RemoteStopLogger.log("app.launch")
    guard let mark = RunInProgressMarker.current() else { return }
    // 요약 화면까지 가서 저장은 됐는데 그 뒤에 죽은 경우를 가려내려고 본다.
    var saved = false
    if let id = UUID(uuidString: mark.runSessionID) {
        var descriptor = FetchDescriptor<SwiftDataFlight>(predicate: #Predicate { $0.id == id })
        descriptor.fetchLimit = 1
        saved = (try? context.fetch(descriptor).first) != nil
    }
    RemoteStopLogger.log("app.prevRunUnfinished", RunInProgressMarker.describe(mark, now: .now, saved: saved))
    RunInProgressMarker.clear()
}
```

#### FetchDescriptor로 지난 러닝의 저장 여부 확인하기

[`FetchDescriptor`](https://developer.apple.com/documentation/swiftdata/fetchdescriptor){:target="_blank"}는 SwiftData 에 "무엇을 어떻게 찾아 달라"고 적는 주문서다. [`#Predicate`](https://developer.apple.com/documentation/foundation/predicate){:target="_blank"}가 조건이고, 여기서는 표시에 적힌 id 와 같은 러닝 기록 하나다. [`fetchLimit`](https://developer.apple.com/documentation/swiftdata/fetchdescriptor/fetchlimit){:target="_blank"}을 1로 두면 하나를 찾는 순간 멈춘다. [`fetch(_:)`](https://developer.apple.com/documentation/swiftdata/modelcontext/fetch%28%5F:%29){:target="_blank"}가 돌려준 배열에 값이 있으면 그 러닝은 앱의 기록으로 저장된 것이다. 표시는 남았는데 기록도 있다면 요약 화면까지 간 뒤에 죽은 경우라서, 좀비 세션과는 다른 일로 가려낼 수 있다.

---

## 시작이 먼저였던 13:59 러닝

메모는 13:59 러닝을 "강제종료 후 재실행, 그 뒤 아이폰에서 시작"이라고 적었다. 아이폰 로그의 순서는 반대다.

```
04:59:08.849Z [workout.start] startOrigin=local 기존세션=없음
04:59:08.893Z [session.change] from=1 to=2
04:59:47.459Z [app.launch]
04:59:47.461Z [app.prevRunUnfinished] start=local mode=standalone 시작후_살아있던=0초 마지막신호후=38초 저장됨=false
04:59:58.048Z [receive] 세션시작=없음 통과=true
```

러닝을 시작한 줄이 먼저 있고 38초 뒤에 앱이 새로 뜬다. 표시는 러닝을 시작할 때만 적으므로, `app.prevRunUnfinished` 가 찍혔다는 것은 이 러닝 도중에 앱이 죽었다는 뜻이다. 강제종료는 러닝을 시작한 뒤에 했다. 13:33 러닝과 13:59 러닝 사이에는 `app.launch` 가 없다. 두 러닝은 같은 프로세스에서 시작했다.

그러니 B 는 한 군데가 다르다. 옛 세션 위에 새 러닝을 올린 것이 아니다. 이 러닝의 세션이 바로 그 남은 세션이다.

마지막 줄의 `세션시작=없음` 이 그 결과다. 워치에서 종료 신호가 왔을 때 새로 뜬 앱은 세션 참조를 갖고 있지 않았다. 끝낼 대상이 없으니 `end()` 는 불리지 않았다.

![아이폰 앱을 러닝 25초쯤에 강제종료하자 아이폰 세션은 end 를 부를 앱 없이 남아 24초 운동으로 저장됐고 워치 세션은 계속 돌아 47초 운동으로 저장됐다](https://pub-1fd8ca6711bd4f3f8b74d88a697b50f9.r2.dev/2026-11-29-RunningProject-63/runway-63-died-run-timeline.png)

17:49 러닝도 같은 모양이다. 시작 11초 뒤에 `app.launch` 와 `app.prevRunUnfinished` 가 찍혔고, 종료 신호를 받은 줄은 `세션시작=없음` 이다.

이 줄에는 믿으면 안 되는 값이 둘 있다. `mode=standalone` 과 `시작후_살아있던=0초` 다. 표시의 mode 와 마지막 생존 시각은 30초마다 도는 `beat` 에서만 갱신된다. 시작하고 30초 안에 죽으면 둘 다 시작할 때 적은 초기값 그대로다. 13:59 러닝은 워치가 미러링을 시작했는데도 standalone 으로 찍혔다. 30초 안에 죽은 러닝에서 읽을 수 있는 값은 `마지막신호후` 하나고, 그 값은 시작부터 재실행까지 걸린 시간이다.

---

## 찍히지 않은 상태 변화

메모가 가장 의심한 자리는 다른 곳이었다. 워치에서 끝낸 러닝은 아이폰 로그에 세션이 끝났다는 줄이 없다.

```
# 17:26 러닝, 아이폰에서 끝냄
08:48:38.648Z [stopWorkout] 세션=상태2 startOrigin=local
08:48:38.718Z [session.change] from=2 to=6
08:48:38.805Z [session.change] from=6 to=3

# 13:33 러닝, 워치에서 끝냄
04:39:14.850Z [receive] 세션시작=1795840439.1434689 통과=true
04:39:15.007Z [vm.done] 정리 끝, navigationPath 비움
04:39:17.135Z [pfd.gone] PFD 가 화면에서 빠짐
```

아이폰에서 끝내면 2, 6, 3 이 다 찍힌다. 워치에서 끝내면 종료 신호를 받고 화면을 정리한 줄만 있고 `session.change` 가 한 줄도 없다. 메모는 이것을 "원격 종료 경로가 `end()` 를 부르지 않는 것 아닌가"로 적었다.

코드는 `end()` 를 부른다. 다만 부른 직후에 하는 일이 다르다.

```swift
// RunWay/Services/HealthKitService+iOS.swift
func resetWorkout() {
    if let session {
        let willEnd = session.state != .ended
        RemoteStopLogger.log("session.end", "상태=\(session.state.rawValue) end호출=\(willEnd) mode=\(runningMode) 시작=\(session.startDate?.timeIntervalSince1970 ?? 0)")
    } else {
        RemoteStopLogger.log("session.end", "세션=없음")
    }
    if let session, session.state != .ended {
        if runningMode == .mirrored {
            builder?.discardWorkout()
        }
        session.end()
    }
    builder = nil
    workout = nil
    session = nil
    startOrigin = nil
    stopOrigin = nil
}
```

#### discardWorkout과 end로 아이폰 세션 닫기

[`discardWorkout()`](https://developer.apple.com/documentation/healthkit/hkworkoutbuilder/discardworkout%28%29){:target="_blank"}은 builder 가 모으던 운동을 저장하지 않고 버린다. 워치와 같이 뛴 러닝은 워치가 건강 앱에 저장하므로, 아이폰 것까지 저장되면 같은 러닝이 두 건이 된다. [`end()`](https://developer.apple.com/documentation/healthkit/hkworkoutsession/end%28%29){:target="_blank"}는 세션을 끝내 달라고 시스템에 요청한다. 요청일 뿐이라 상태가 실제로 3이 됐다는 소식은 나중에 delegate 로 따로 온다.

`session.change` 줄은 그 delegate 콜백에서 찍는다. 아이폰에서 끝내는 경로는 콜백이 올 때까지 `session` 참조를 쥐고 있다. 워치에서 끝내는 경로는 `end()` 다음 줄에서 `session = nil` 로 참조를 놓는다. 소식을 받을 객체를 바로 놓아 버려서 콜백이 오지 않는 것으로 보인다.

로그만으로는 "끝났는데 소식을 못 들은 것"과 "끝나지 않은 것"을 가를 수 없다. 두 경우 모두 줄이 없기 때문이다. 이 빌드에서는 `end()` 를 실제로 불렀는지조차 로그에 남지 않았다. 위 코드 맨 앞의 `session.end` 줄은 이 분석 뒤에 넣었다. 세션이 없어서 못 부른 것인지, 어떤 상태의 세션에 불렀는지가 이제 한 줄로 남는다.

---

## 건강 앱이 가른 답

로그가 가르지 못한 것은 건강 앱이 갈랐다. 건강 앱의 운동 기록에는 출처 기기가 적혀 있다.

| 러닝 | 끝낸 쪽 | 아이폰 앱 | 건강 앱에 남은 운동 |
|---|---|---|---|
| 13:33 | 워치 | 살아 있음 | 워치 1건 |
| 13:59 | 워치 | 도중에 강제종료 | 아이폰 24초, 워치 47초 |
| 17:23 | 워치 | 살아 있음 | 워치 1건 |
| 17:49 | 워치 | 도중에 강제종료 | 아이폰 3초, 워치 31초 |

워치에서 정상으로 끝낸 두 러닝에는 아이폰 출처 운동이 없다. `discardWorkout()` 과 `end()` 가 먹혔다는 뜻이다. `session.change` 가 찍히지 않은 것은 세션이 남아서가 아니었다.

앱을 강제종료한 두 러닝에만 아이폰 출처의 짧은 운동이 붙어 있다. 버려 줄 앱이 없으니 시스템이 남은 세션을 마감해 그대로 저장한 것이다. 길이는 강제종료한 시각도 알려 준다. 13:59:08 에 시작해 24초짜리가 남았으니 13:59:33 쯤 죽었고, 재실행은 그 14초 뒤다. 로그의 `마지막신호후=38초` 로는 알 수 없던 값이다.

두 가설을 가른다고 본 미러링 차이도 여기서 지워진다. 17:49 러닝은 워치가 미러링을 건너뛴 러닝인데도 아이폰 운동이 남았다. 세션이 남는 조건은 미러링이 아니라 러닝 도중 아이폰 앱이 죽었는가다.

---

## 마지막 러닝에서만 빠지는 줄

메모에는 "`watch.finished` 가 두 러닝 연속으로 빠졌다. 건강 앱에 저장됐는지 확인"이라는 항목도 있었다. 다시 세어 보니 13:33 과 13:59 러닝의 `watch.finished` 는 둘 다 로그에 있었다. 빠진 것은 맨 끝 17:49 러닝 하나였다.

```
08:49:51.415Z [watch.finishing] 워크아웃 마무리 시작
08:49:51.469Z [session.change] from=6 to=3
08:49:51.470Z [watch.state] toState=3 처리=other
08:49:51.700Z [watch.pfd.gone] touchdown이동=true 세션=상태3 화면=touchdown
```

다른 러닝은 `watch.finishing` 뒤 2초 안에 `watch.finished` 가 찍혔는데 이 러닝은 로그가 여기서 끝난다. 저장 함수가 돌아오지 않은 것처럼 보인다. 하지만 건강 앱에는 31초짜리 워치 운동이 있었다.

원인은 줄을 찍는 순서와 보내는 순서였다.

```swift
// RunWayWatch Watch App/Services/HealthKitService+watch.swift
RemoteStopLogger.log("watch.finishing", "워크아웃 마무리 시작")
await finishWatchWorkout(at: date)
RemoteStopLogger.log("watch.finished", "워크아웃 마무리 끝")
```

```swift
func finishWatchWorkout(at date: Date) async {
    do {
        if let session, session.state != .ended {
            session.end()
        }
        try await builder?.endCollection(at: date)
        workout = try await builder?.finishWorkout()
    } catch {
        RemoteStopLogger.log("watch.finish.failed", RemoteStopLogger.describe(error))
        alertPublisher.send(AlertContext.workoutSessionFailed)
    }
    WatchConnectivityService.sendDiagnosticLog()
}
```

#### endCollection과 finishWorkout으로 워치 운동 저장하기

[`endCollection(at:)`](https://developer.apple.com/documentation/healthkit/hkworkoutbuilder/endcollection%28withend:completion:%29){:target="_blank"}은 builder 에게 그 시각까지만 값을 모으라고 한다. [`finishWorkout()`](https://developer.apple.com/documentation/healthkit/hkworkoutbuilder/finishworkout%28completion:%29){:target="_blank"}이 모은 값을 운동 한 건으로 묶어 건강 앱에 저장하고 그 `HKWorkout` 을 돌려준다. 돌려주는 값이 optional 이라, 오류를 던지지 않으면서 nil 이 올 수도 있다.

`finishWatchWorkout` 은 맨 끝에서 워치의 로그 파일을 아이폰으로 보낸다. `watch.finished` 줄은 그 함수가 돌아온 뒤에 찍힌다. 파일이 떠난 다음에 적힌 줄이라, 가장 최근 러닝의 `watch.finished` 는 다음 전송 때에야 아이폰에 도착한다. 맨 끝 러닝에서 이 줄이 없는 것은 언제나 그렇다.

같은 코드에서 하나가 더 보인다. `watch.finished` 는 함수가 돌아왔다는 줄이지 저장됐다는 줄이 아니다. `finishWorkout()` 이 nil 을 돌려줘도 똑같이 찍힌다.

메모의 "13:33 러닝의 세션이 상태 3으로 20분 동안 남아 있었다"도 같은 종류의 오독이었다. 13:59 러닝을 시작할 때 워치에 `watch.reset 세션=상태3` 이 찍힌 것을 그렇게 읽었는데, 상태 3은 ended 다. 워치의 `resetWorkout()` 은 `end()` 를 부르지 않고 참조만 비운다. 20분 전에 끝난 세션의 참조를 다음 러닝을 시작하면서 비운 줄이다.

---

## 15초 침묵 경고의 빈자리

17:23 러닝에서는 아이폰에 `watch.silent` 가 세 번 찍혔다. 워치의 심박수와 cadence 가 15초 넘게 오지 않으면 찍는 줄이고, 화면에는 "워치 데이터 없음" 경고가 뜬다.

```
08:23:36.895Z [watch.silent] 15초째 워치 데이터 없음
08:23:58.900Z [watch.silent] 15초째 워치 데이터 없음
08:24:49.898Z [watch.silent] 15초째 워치 데이터 없음
```

메모는 원인을 워치의 전송 함수로 봤다. 아이폰이 닿지 않으면 조용히 return 하는 guard 가 있기 때문이다. 그럴듯하지만 이 로그로는 맞다고도 틀리다고도 할 수 없다. 워치가 그 guard 에서 돌아갔는지를 남기는 줄이 없었다.

로그가 말해 주는 것은 두 가지다. `watch.silent` 는 한 번 끊길 때 한 번만 찍히고 값이 다시 오면 풀린다. 3분이 안 되는 러닝에 세 번 찍혔으니 계속 끊긴 것이 아니라 끊겼다 이어졌다를 되풀이했다. 그리고 파일 전체를 세어 보면 이 줄은 27번 있다. 10월의 러닝들에도 한 번에 여러 줄씩 있었다. 이날만의 일이 아니다.

그래서 guard 에 줄을 넣었다.

```swift
// RunWayWatch Watch App/Services/WatchConnectivityService+watchOS.swift
func sendHealthData() {
    guard WCSession.default.activationState == .activated else { return }
    // 여기서 조용히 버리면 아이폰에는 "워치 데이터 없음"만 뜨고 이유가 안 남는다.
    guard session.isReachable else {
        if !didLogHealthDrop {
            didLogHealthDrop = true
            RemoteStopLogger.log("watch.health.dropped", "아이폰이 안 닿아 건강 데이터를 못 보냄")
        }
        return
    }

    let now = Date()
    guard now.timeIntervalSince(lastHealthSentTime) >= 3.0 else { return }
    lastHealthSentTime = now
    if didLogHealthDrop {
        didLogHealthDrop = false
        RemoteStopLogger.log("watch.health.resumed", "건강 데이터 다시 보냄")
    }

    let message: [String: Any] = [
        "heartRate": viewModel?.healthData.heartRate ?? 0,
        "cadence": viewModel?.healthData.cadence ?? 0,
        "activeEnergy": viewModel?.healthData.activeEnergy ?? 0
    ]
    session.sendMessage(message, replyHandler: nil, errorHandler: nil)
}
```

#### isReachable과 sendMessage로 건강 데이터 보내기

[`isReachable`](https://developer.apple.com/documentation/watchconnectivity/wcsession/isreachable){:target="_blank"}은 상대 기기의 앱과 지금 바로 메시지를 주고받을 수 있는지다. [`sendMessage(_:replyHandler:errorHandler:)`](https://developer.apple.com/documentation/watchconnectivity/wcsession/sendmessage%28%5F:replyhandler:errorhandler:%29){:target="_blank"}는 그 통로로 dictionary 하나를 보낸다. 상대가 닿지 않을 때 부르면 실패하므로 앞에서 `isReachable` 로 거른다.

끊긴 동안에는 이 함수가 계속 불리므로 줄이 쌓이지 않게 `didLogHealthDrop` 으로 끊길 때 한 줄, 다시 보낼 때 한 줄만 남긴다. 아이폰의 `watch.silent` 시각과 워치의 `watch.health.dropped` 시각이 맞물리면 메모의 추측이 맞는 것이고, 맞물리지 않으면 다른 곳을 봐야 한다.

다른 곳의 후보는 같은 코드의 마지막 줄에 있다. `errorHandler` 가 nil 이다. `isReachable` 이 true 인데도 전송이 실패하면 그 실패는 어디에도 남지 않는다.

---

## 정리

메모의 판단과 그것을 가른 근거를 나란히 놓으면 이렇다.

| 메모의 판단 | 결과 | 가른 것 |
|---|---|---|
| 강제종료하고 다시 켠 뒤에 러닝을 시작했다 | 틀림. 시작이 먼저다 | 로그 줄의 순서 |
| 미러링 세션이 참조를 덮어썼다 | 틀림. 받는 코드가 없다 | 코드 |
| 원격 종료 경로가 `end()` 를 안 부른다 | 틀림. 부르고 바로 참조를 놓는다 | 코드와 건강 앱 |
| `watch.finished` 가 없으니 저장이 안 됐을 수 있다 | 틀림. 전송이 먼저 떠났다 | 코드와 건강 앱 |
| 상태 3인 세션이 20분 동안 살아 있었다 | 틀림. 3은 끝난 상태다 | 상태 값의 뜻 |
| 경고는 닿지 않을 때의 조용한 return 때문이다 | 가를 줄이 없었다 | 줄을 새로 넣음 |

여섯 가운데 셋은 "줄이 없다"에서 출발했다. `end()` 와 `watch.finished` 와 경고의 원인이다. 줄이 없는 이유는 셋이었다. 그 일이 일어나지 않았거나, 일어났는데 찍는 코드가 없었거나, 찍었는데 아직 보내지지 않았다. 로그만 보고는 셋을 구분할 수 없고, 구분해 준 것은 줄을 찍는 코드의 위치였다.

앱이 쓴 로그는 앱이 아는 것만 적는다. 좀비 세션은 앱이 모르는 곳에 남는 것이라, 앱 바깥의 기록인 건강 앱이 마지막 답을 줬다. 출처별 운동 건수와 길이가 `end()` 가 먹혔는지와 앱이 언제 죽었는지를 둘 다 알려 줬다.

문제의 범위도 처음 생각보다 좁아졌다. 세션이 남고 아이폰 출처의 짧은 운동이 한 건 더 저장되는 것은 러닝 도중에 아이폰 앱이 죽었을 때뿐이다. 워치에서 정상으로 끝낸 러닝은 건강 앱에 한 건만 남는다. 그래서 1.5 에는 표시와 로그만 넣었다. 남은 세션을 앱이 되찾는 `recoverActiveWorkoutSession` 은 부르는 순간 세션이 앱에 다시 붙어서, 무엇을 살리고 무엇을 버릴지 정하는 규칙이 같이 있어야 한다.

---

## 참고자료

- [Running workout sessions (Apple)](https://developer.apple.com/documentation/healthkit/running-workout-sessions){:target="_blank"}
- [HKWorkoutSessionState (Apple)](https://developer.apple.com/documentation/healthkit/hkworkoutsessionstate){:target="_blank"}
- [WWDC23: Build a multi-device workout app](https://developer.apple.com/videos/play/wwdc2023/10023/){:target="_blank"}
