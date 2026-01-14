# User Flows

> **Purpose:** Define step-by-step user journeys through the application.  
> Link from: `product/prd.md` under "User Flows" section.

## Template for Each User Flow

```
## Flow Name: [Descriptive name of what user is trying to accomplish]

### User Goal
[What does the user want to achieve?]

### Preconditions
[What must be true before this flow can start?]
- [ ] [Condition 1]
- [ ] [Condition 2]

### Happy Path (Main Flow)
This is the ideal scenario where everything works perfectly.

| Step | User Action | System Response | Notes |
|------|-------------|-----------------|-------|
| 1 | [User does X] | [System shows Y] | [Any details?] |
| 2 | [User does X] | [System shows Y] | [Any details?] |
| ... | ... | ... | ... |
| N | [User completes goal] | [System confirms] | [Success message] |

### Success Criteria
- [ ] User has [achieved goal]
- [ ] System shows [confirmation]
- [ ] Data is [saved/synced/updated]

### Alternative Flows
#### Alternative 1: [Description of alternative path]
- Step 1: [Different action]
- Step 2: [Different action]
- Result: [Different outcome, still successful]

### Error Scenarios

#### Scenario 1: [What can go wrong?]
- **Precondition:** [What caused this error?]
- **User sees:** [Error message or behavior]
- **What system does:** [Recovery action]
- **User can:** [Options to recover]

### Edge Cases
- **Network loss during flow:** [What happens?]
- **App backgrounding mid-flow:** [What state is preserved?]
- **Insufficient permissions:** [How do we ask for permissions?]
- **Device-specific issues:** [iOS vs Android differences?]
- **Rapid user actions:** [What if user taps twice quickly?]

### Performance Targets
- **Time to complete flow:** [e.g., < 10 seconds]
- **Network requests:** [Number and size]
- **Data stored:** [How much local storage?]

```

---

## Example Flows (Using Counter App)

### Flow 1: Increment Counter

**User Goal:** Increase the counter by 1

**Preconditions:**
- [ ] App is running
- [ ] Counter screen is visible
- [ ] Counter is initialized

**Happy Path:**

| Step | User Action | System Response | Notes |
|------|-------------|-----------------|-------|
| 1 | User taps "+" button | Button shows pressed state | Visual feedback important |
| 2 | - | Counter value increases by 1 | Immediate, no network needed |
| 3 | - | New value is displayed | Large, easy to read |
| 4 | - | Value is saved to device | Silent, no confirmation needed |

**Success Criteria:**
- [ ] Counter value increased by exactly 1
- [ ] New value displays immediately
- [ ] Value persists after app restart

**Alternative Flows:**
*(None for simple counter feature)*

**Error Scenarios:**
- **Scenario 1: Storage is full**
  - **Precondition:** Device storage is completely full
  - **User sees:** No error (persist silently fails)
  - **What system does:** Keep count in memory, warn on app restart
  - **User can:** Free storage and restart app

- **Scenario 2: Permission denied to write files**
  - **Precondition:** App doesn't have file permission
  - **User sees:** Count works but doesn't persist
  - **What system does:** Keep count in memory only
  - **User can:** Close and reopen app, count resets to 0

**Edge Cases:**
- **Rapid taps:** If user taps + button 10 times rapidly, counter should show 10 (one increment per tap)
- **App backgrounding:** User taps +, app goes to background, comes back to foreground → Counter should show incremented value
- **Device rotation:** Counter state should persist through rotation
- **Low battery mode:** Should not prevent incrementing

**Performance Targets:**
- **Time to increment:** < 100ms (immediate visual feedback)
- **Time to save:** < 1 second (async, non-blocking)
- **No network:** Fully offline capable

---

### Flow 2: Decrement Counter

**User Goal:** Decrease the counter by 1

**Preconditions:**
- [ ] App is running
- [ ] Counter screen is visible
- [ ] Counter is initialized

**Happy Path:**

| Step | User Action | System Response | Notes |
|------|-------------|-----------------|-------|
| 1 | User taps "-" button | Button shows pressed state | Visual feedback important |
| 2 | - | Counter value decreases by 1 | Immediate, no network needed |
| 3 | - | New value is displayed | Large, easy to read |
| 4 | - | Value is saved to device | Silent, no confirmation needed |

**Success Criteria:**
- [ ] Counter value decreased by exactly 1
- [ ] New value displays immediately
- [ ] Value persists after app restart

**Edge Cases:**
- **Negative numbers:** Should counter go below 0? (Design decision: Yes, allows tracking deficits)
- **Large negative numbers:** Display should be readable even for "-999"
- **App backgrounding:** State should persist

---

### Flow 3: App Restart (State Persistence)

**User Goal:** Close and reopen app, counter should be where it was left

**Preconditions:**
- [ ] User has incremented/decremented counter
- [ ] Counter has been saved

**Happy Path:**

| Step | User Action | System Response | Notes |
|------|-------------|-----------------|-------|
| 1 | User closes app | App saves counter to device | Graceful shutdown |
| 2 | User waits 5 seconds | - | Simulate real-world time |
| 3 | User opens app | App loads counter from device | Async operation |
| 4 | - | Counter shows previous value | Exactly the same as before |
| 5 | - | App ready for interaction | Counter + and - buttons work |

**Success Criteria:**
- [ ] Counter displays exact previous value (not off by 1)
- [ ] No loss of count data
- [ ] App loads in < 2 seconds

**Error Scenarios:**
- **Scenario 1: Storage file corrupted**
  - **Precondition:** File was damaged/deleted
  - **User sees:** Counter starts at 0
  - **What system does:** Resets to 0, logs error
  - **User can:** Start counting again

- **Scenario 2: File doesn't exist (first launch)**
  - **Precondition:** App installed fresh
  - **User sees:** Counter starts at 0
  - **What system does:** Creates new file
  - **User can:** Begin counting

**Edge Cases:**
- **Very long app closure:** App closed for days → Counter still loads correctly
- **iOS app terminated in background:** Counter loads correctly
- **Android app process killed:** Counter loads correctly
- **Extreme values:** Counter at 999,999 → Loads and displays correctly

**Performance Targets:**
- **Load time:** < 500ms
- **File size:** < 1 KB
- **No network:** Fully offline capable

---

## Tips for Writing User Flows

### ✅ DO:

1. **Be specific about steps**
   - ❌ Bad: "User enters data"
   - ✅ Good: "User enters their email address into the email field"

2. **Include error cases**
   - Network failure
   - Permission denied
   - Invalid input
   - Device-specific quirks

3. **Think about edge cases**
   - What if something happens twice quickly?
   - What if app is backgrounded?
   - What if device is rotated?
   - What if permissions change?

4. **Define success clearly**
   - How do we know the flow succeeded?
   - What should the user see?
   - What should be saved?

5. **Include performance targets**
   - How fast should it be?
   - How much data should be used?

### ❌ DON'T:

1. **Be vague**
   - ❌ "User logs in" (what does that mean?)
   - ✅ "User enters email, password, taps login button, waits for validation"

2. **Skip error scenarios**
   - Users will lose network mid-flow
   - Users will deny permissions
   - Users will do unexpected things

3. **Assume happy path only**
   - Every feature has failures
   - Design for them upfront

4. **Forget about offline**
   - If it uses network, what happens when network dies?
   - Can user recover?

---

## Connecting to Other Documents

- **[prd.md](prd.md)** — Referenced as "User Flows" section
- **[ui_kit.md](ui_kit.md)** — Design for screens mentioned in flows
- **[constraints.md](constraints.md)** — Performance targets from constraints

---

**Remember:** Every user flow should be testable. "User clicks button and counter increases" is testable. "User intuitively understands the counter" is not.

