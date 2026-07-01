# Tool-call loop test log

Run: `uv run main.py`（以下為個別測試 prompt 的紀錄，2026-07-01）

## Prompt 1: "台北現在天氣如何？"

```
[tool_use] get_weather({'city': 'Taipei'})
[tool_result] Taipei: 🌤️  +27°C
```

**最終回答：** 台北現在的天氣是 🌤️ 多雲，氣溫約 27°C。

**流程：** user 問天氣 → Claude 判斷需要 `get_weather` → 呼叫 wttr.in API（`https://wttr.in/Taipei?format=3`）→ 拿到結果字串 → 送回 Claude → `end_turn`，組成中文回答。一輪工具呼叫即結束。

---

## Prompt 2: "1234 * 5678 等於多少？"

```
[tool_use] calculate({'expression': '1234 * 5678'})
[tool_result] 7006652
```

**最終回答：** 1234 * 5678 = 7,006,652

**流程：** user 問數學題 → Claude 判斷需要 `calculate` → 用 AST 安全運算（非 `eval()`）算出 `1234 * 5678 = 7006652` → 送回 Claude → `end_turn`，組成回答。一輪工具呼叫即結束。

---

## Prompt 3: "現在幾點，然後幫我算 999 * 999"（兩個工具）

```
[tool_use] get_current_time({})
[tool_result] 2026-07-01 04:59:48
[tool_use] calculate({'expression': '999 * 999'})
[tool_result] 998001
```

**最終回答：**
- 現在時間：2026年7月1日 04:59:48
- 計算結果：999 × 999 = 998,001

**流程：** user 一次問兩件事 → Claude 先呼叫 `get_current_time` 拿到時間 → 結果送回 Claude → Claude 接著呼叫 `calculate` 算 999*999 → 結果送回 Claude → `end_turn`，把兩個結果整合成一則回答。

這個例子展示了 `while True` 迴圈的必要性：Claude 依序呼叫了**兩次不同工具**（兩輪 `tool_use` → `tool_result` 來回），迴圈持續送出更新後的 `messages` 直到 `stop_reason == "end_turn"` 才停止。

---

## 結論

三個 prompt 都正確觸發了對應的工具：
| Prompt | 呼叫工具 |
|---|---|
| 台北現在天氣如何？ | `get_weather` |
| 1234 * 5678 等於多少？ | `calculate` |
| 現在幾點，然後幫我算 999 * 999 | `get_current_time` → `calculate`（兩次） |
