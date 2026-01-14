# Non-Goals - What We Won't Build

> **Purpose:** Explicitly state what we will NOT build to prevent scope creep.  
> Link from: `product/prd.md` under "Non-Goals" section.

## Why Non-Goals Matter

**Problem:** Teams waste time building features that aren't critical or that can wait.

**Solution:** Explicit non-goals prevent scope creep and keep everyone aligned.

**Benefit:** Ship faster by focusing on what matters most.

---

## Template for Each Non-Goal

```markdown
## Feature Name: [What we're NOT building]

### What We're Excluding
[Description of the feature we're not building]

### Why Not (Rationale)
[1-2 sentences explaining why we're skipping this]

### Impact of Exclusion
[What problem does excluding this solve?]

### If Users Need This (Alternative)
[What should users do instead? Point to alternative approach]

### Future Consideration
- [ ] v1.1 (revisit soon after launch)
- [ ] v2 (revisit after gathering user data)
- [ ] Later (low priority, revisit if demand)
- [ ] Never (permanently excluded)

### Estimated Effort (if we did it)
[e.g., "Would add 2-3 weeks to development"]
```

---

## Example Non-Goals (Counter App)

```markdown
## Feature: Advanced Statistics

### What We're Excluding
Charts showing counter history over time, trend analysis, daily/weekly/monthly breakdowns

### Why Not
Not needed for MVP. Keep first version simple to ship fast and get user feedback.

### Impact of Exclusion
Simpler codebase. Faster shipping. Users can suggest if they need stats.

### If Users Need This
Users can track manually or use calculator app. We'll add stats in v1.1 if requested.

### Future Consideration
[x] v1.1 (revisit soon after launch)

### Estimated Effort
3-5 days of development


## Feature: Cloud Sync

### What We're Excluding
Syncing counter value across devices (phone → tablet → web)

### Why Not
Adds complexity. First version is single-device, single-user.

### Impact of Exclusion
Simpler backend. Faster development. Users only see data on one device.

### If Users Need This
Sync manually by copying number. Cloud sync planned for v2.

### Future Consideration
[ ] v2 (revisit after gathering user data)

### Estimated Effort
1-2 weeks of backend development


## Feature: Themes

### What We're Excluding
Custom themes, dark mode, light mode toggle

### Why Not
Extra work. Material 3 provides default theme that works well. Can enhance later.

### Impact of Exclusion
Simpler code. Faster shipping. Consistent look on all phones.

### If Users Need This
Material 3 handles most theming automatically. Dark mode comes for free.

### Future Consideration
[ ] Later (if design feedback demands it)

### Estimated Effort
1-2 days
```

---

## Real-World Non-Goals (Complex App Example)

```markdown
## Feature: Tablet Support (iPad Optimization)

### What We're Excluding
iPad-optimized layouts, split-view support, multi-window support

### Why Not
- iPhone is 80% of user base
- iPad optimization adds 1-2 weeks
- Ship to phones first, validate with users
- Add iPad support in v1.1 if iPad users are significant

### Impact of Exclusion
- Faster to market on core platform
- UI works on iPad but not optimized
- No split-view in landscape
- Simpler codebase to maintain

### If Users Need This
- App works on iPad, just not optimized for screen size
- Recommend using on iPhone if possible
- We'll optimize for iPad based on usage data

### Future Consideration
[x] v1.1 (revisit soon after launch)

### Estimated Effort
1-2 weeks for full iPad optimization


## Feature: Offline-First Sync

### What We're Excluding
Complex offline mode where all data is available without network, with automatic sync when back online

### Why Not
- Dramatically increases complexity
- Most users have constant network access
- First version: online-first with basic offline fallback
- Add full offline-first in v2 if needed

### Impact of Exclusion
- Simpler architecture
- Faster development and shipping
- Better real-time features (live sync possible)
- Reduced storage requirements

### If Users Need This
- Users must be online to use most features
- Data available from last sync cached offline
- Full offline-first sync planned for v2

### Future Consideration
[ ] v2 (revisit after gathering usage data on feature importance)

### Estimated Effort
2-3 weeks for full offline implementation


## Feature: Social Login (OAuth)

### What We're Excluding
Sign in with Google, Sign in with Apple, Sign in with Facebook, etc.

### Why Not
- Email/password is sufficient for MVP
- OAuth adds external dependencies
- More complexity for small user base
- Can add in v1.1 if user request is strong

### Impact of Exclusion
- Simpler authentication
- No dependency on Google/Apple APIs
- Faster to market
- Traditional email signup familiar to users

### If Users Need This
- Email/password is reliable alternative
- OAuth will be offered in v1.1
- We'll monitor signup friction

### Future Consideration
[ ] v1.1 (revisit after analyzing signup metrics)

### Estimated Effort
3-5 days to add OAuth to existing auth system


## Feature: Push Notifications

### What We're Excluding
Push notifications for any feature, alerts, or updates

### Why Not
- Adds Firebase or similar dependency
- Not essential for MVP
- Can gather requirements from users first
- Add in v2 if analytics shows high user churn

### Impact of Exclusion
- No background messaging capability
- Users won't get notified of updates
- Simpler backend
- Less infrastructure to maintain

### If Users Need This
- Users can open app to see updates
- Notifications will be implemented in v2
- We'll use Firebase Cloud Messaging when added

### Future Consideration
[ ] v2 (revisit after analyzing app retention)

### Estimated Effort
1 week to implement Firebase notifications end-to-end


## Feature: Web Version

### What We're Excluding
Web app at web.example.com, Progressive Web App (PWA), web access to any features

### Why Not
- Focus is mobile-first (Flutter mobile app)
- Web requires different tech stack (React, Vue, etc.)
- Ship mobile first, validate with users
- If web is needed, will build as separate project

### Impact of Exclusion
- 100% focus on mobile platform
- Simpler architecture
- Faster shipping
- No web infrastructure needed

### If Users Need This
- Mobile app is the only way to use service
- Web version (if demand warrants) will be separate project
- Not planned for v1 or v2

### Future Consideration
[ ] Never (separate product if built)

### Estimated Effort
2-3 months for full-featured web version (different team)


## Feature: Internationalization (i18n)

### What We're Excluding
Multi-language support, right-to-left layout, regional customizations

### Why Not
- Ship English version first
- Understand user base before localizing
- i18n adds complexity to codebase
- Add languages in v1.1 based on user locations

### Impact of Exclusion
- English-only app
- Simpler codebase
- No translation infrastructure
- Faster shipping

### If Users Need This
- App is English only
- Internationalization will be added in v1.1
- We'll measure user locations from analytics

### Future Consideration
[ ] v1.1 (revisit after 1000+ downloads)

### Estimated Effort
1 week per language to localize and test
```

---

## Communicating Non-Goals

### To Product Stakeholders
"We're deliberately excluding [feature] from v1 to ship faster. We'll revisit based on user feedback."

### To Engineers
"This is not in scope for v1. Don't implement it. If asked, refer to this document."

### To Users
"We heard your request for [feature]. We're prioritizing [current features] first. This is planned for [version] if demand warrants."

---

## Decisions After Listing Non-Goals

### If User Demand Is Strong
"Users consistently request [feature]. Move from v2 to v1.1. Update timeline."

### If Feature Is Problematic Without It
"Feature [X] doesn't work well without [non-goal]. Revise non-goal decision."

### If Effort Is Lower Than Expected
"[Non-goal] is simpler than estimated. Add to v1 to ship more complete product."

---

## Template: Non-Goals Tracking

Keep this updated as you make decisions:

| Feature | v1 Status | Rationale | Revisit | Effort |
|---------|-----------|-----------|---------|--------|
| [Feature] | ✗ Not included | [Reason] | v1.1 | [Estimate] |
| [Feature] | ✗ Not included | [Reason] | v2 | [Estimate] |
| [Feature] | ✗ Not included | [Reason] | Never | [Estimate] |

---

## Related Documents
- **[prd.md](prd.md)** — Links to this document
- **[constraints.md](constraints.md)** — Technical constraints (different from non-goals)

---

**Remember:** Saying "no" to features is how you ship on time. Non-goals are decisions, not regrets.

