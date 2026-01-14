# Constraints - Technical & Business Limits

> **Purpose:** Document constraints that limit implementation choices.  
> Link from: `product/prd.md` under "Technical Constraints" section.

## Platform Constraints

### iOS Requirements
- **Minimum Version:** iOS 14.0
- **Supported Versions:** iOS 14.0+
- **Devices:** iPhone (not iPad-optimized in v1)
- **Required Capabilities:**
  - Network (for sync, optional for offline mode)
  - Camera (if using photo features)
  - Microphone (if using voice features)
  - Biometric (optional, Face ID / Touch ID)

### Android Requirements
- **Minimum API Level:** 28 (Android 9.0)
- **Target API Level:** 34 (Android 14)
- **Device Types:** Phone (7-inch minimum)
- **Required Capabilities:**
  - Network
  - Camera (if needed)
  - Biometric (optional, fingerprint)

### App Store / Play Store Constraints
- **Privacy Policy:** Required, linked in app settings
- **App Permissions:** Only request necessary permissions
- **Content Rating:** [E.g., "Unrestricted" / "12+" / "17+"]
- **Localization:** English minimum, expand if needed
- **Screenshots:** Provide for both portrait orientations

---

## Performance Constraints

### App Size Budget
- **Download Size:** 25 MB (APK + IPA combined)
- **Installed Size:** 50 MB (on-device)
- **Over-the-air updates:** 5 MB maximum

### Startup Performance
- **Cold Start:** < 3 seconds (Pixel 6 / iPhone 12 reference device)
- **Warm Start:** < 1 second
- **Time to Interactive:** < 2 seconds
- **First Meaningful Paint:** < 1.5 seconds

### Runtime Performance
- **Frame Rate:** 60 FPS minimum (120 FPS target on high-end devices)
- **Jank:** < 5% of frames should drop below 60 FPS
- **Memory Usage:** < 150 MB (RAM) during normal usage
- **Peak Memory:** < 200 MB (during intensive operations)

### Battery Impact
- **Active Use:** < 5% battery drain per hour
- **Background:** < 0.5% per hour
- **Idle (backgrounded):** < 0.1% per hour
- **Location Services:** Only enable when actively used

### Network Performance
- **API Latency Target:** < 500ms p95 (95th percentile)
- **API Success Rate:** > 99.5%
- **Offline Capability:** [Full / Partial / None] — Define per feature
- **Data Usage:** < 10 MB per month (typical user)
- **Sync Frequency:** Not more than once per 5 minutes

### Build Performance
- **Android build time:** < 5 minutes (clean build)
- **iOS build time:** < 8 minutes (clean build)
- **Test execution:** < 2 minutes (all tests)
- **Hot reload:** < 2 seconds

---

## Security & Privacy Constraints

### Data Protection

#### Sensitive Data (PII)
**Definition:** Email, phone number, address, biometric data, financial information

**Storage Rules:**
- ❌ Never store in SharedPreferences or UserDefaults
- ❌ Never log sensitive data
- ✅ Use platform secure storage (iOS Keychain, Android Keystore)
- ✅ Encrypt at rest with AES-256
- ✅ Transmit over HTTPS only
- ✅ Purge when user logs out

#### Authentication Tokens
**Storage:**
- ✅ Use secure storage (Keychain/Keystore)
- ❌ Never store in local files
- ❌ Never store in SharedPreferences
- **Expiration:** 7 days (configurable)
- **Refresh:** Auto-refresh before expiration
- **Revocation:** On logout, delete immediately

#### Payment Information
- ❌ Never store credit card data locally
- ✅ Use platform-native payment APIs (Apple Pay, Google Pay)
- ✅ Use PCI-DSS compliant payment processor
- ✅ All transactions over HTTPS

### Authentication & Authorization

**Authentication Methods:**
- Email + Password (minimum)
- Biometric (optional: Face ID, Touch ID, Fingerprint)
- Session token (JWT or similar)

**Authorization Model:**
- [Define: Role-based, Permission-based, or Custom]
- All API endpoints require authentication token
- Token validation on every request
- Rate limiting: 5 failed login attempts → 15 minute lockout

### Network Security
- **HTTPS Only:** All traffic encrypted
- **Certificate Pinning:** [Yes / No] (if Yes, define how)
- **HSTS:** Enabled on all endpoints
- **TLS Version:** 1.2 minimum

### Code Security
- ❌ No hardcoded API keys, secrets, or credentials
- ❌ No logging of sensitive information (passwords, tokens)
- ❌ No use of `eval()` or dynamic code execution
- ✅ Input validation on all user input
- ✅ SQL injection protection (using ORMs)
- ✅ Regular dependency updates

### Compliance

**GDPR (if EU users):**
- [ ] Privacy policy in place
- [ ] User consent for data collection
- [ ] Right to access user data
- [ ] Right to delete user data
- [ ] Data breach notification protocol

**CCPA (if California users):**
- [ ] Privacy notice
- [ ] User access to personal information
- [ ] Right to opt-out of data sales
- [ ] Non-discrimination for opting out

**HIPAA (if health data):**
- [ ] Business Associate Agreement (BAA)
- [ ] Encryption at rest and in transit
- [ ] Audit logging
- [ ] Access controls

---

## Offline Capability

### Define Per Feature

| Feature | Offline Support | Sync Behavior |
|---------|-----------------|---------------|
| [Feature 1] | [Full / Partial / None] | [When back online?] |
| [Feature 2] | [Full / Partial / None] | [When back online?] |

### Example: Counter Feature
- **Offline Support:** Full
- **Sync Behavior:** N/A (no backend)
- **Local Storage:** Counter value persisted to file
- **Network:** Not required

### Example: Messaging Feature
- **Offline Support:** Partial
  - ✓ Can view message history
  - ✓ Can compose messages
  - ✗ Cannot send messages
- **Sync Behavior:** Queue messages, send when online
- **Conflict Resolution:** Last-write-wins

---

## Device & OS-Specific Constraints

### iOS-Specific
- **Notch/Dynamic Island:** Safe area respected
- **Landscape Mode:** [Supported / Unsupported]
- **Split View (iPad):** [Supported / Unsupported] (v1)
- **Face ID / Touch ID:** Biometric auth supported
- **App Clips:** [Not supported in v1]

### Android-Specific
- **Notification Runtime Permission:** Request if Android 13+
- **Photos Runtime Permission:** Request if Android 6+
- **Location Runtime Permission:** Request before use
- **Foldable Devices:** [Not optimized in v1]
- **Multi-window:** [Supported / Unsupported]

---

## Third-Party Service Constraints

### Required Services
| Service | Purpose | Constraints |
|---------|---------|-------------|
| [Service 1] | [Use case] | [Rate limits, costs, etc.] |
| [Service 2] | [Use case] | [Rate limits, costs, etc.] |

### Example: Firebase
- **Firebase Authentication:** Used for user auth
- **Firebase Firestore:** Used for data sync
- **Firebase Storage:** Used for image uploads
- **Rate Limits:** 50 reads/sec per database
- **Costs:** [Budget limit per month]
- **Fallback:** [What if Firebase is down?]

---

## Technical Debt Constraints

### Existing Systems to Integrate
- [Legacy system name]: [Integration approach]
- [External API]: [Compatibility version]

### Deprecation Timeline
- [Old library]: Deprecate by [date]
- [Old pattern]: Migrate existing code by [date]

### Migration Constraints
- Cannot break existing user data
- Must maintain backwards compatibility
- Gradual rollout if affecting users

---

## Budget & Timeline Constraints

### Development Timeline
- **Feature Freeze:** [Date]
- **Beta Release:** [Date]
- **Public Release:** [Date]
- **Post-Launch Support:** [Ongoing / Limited to date]

### Team & Resources
- **Engineers Available:** [Number]
- **Design Resources:** [How much time?]
- **QA Resources:** [How much time?]
- **Budget:** [Total for project]

### Licensing
- **Open Source:** Prefer MIT/Apache 2.0
- **Proprietary Code:** [Budget for licenses]
- **Fonts:** [Budget for commercial fonts]

---

## Example Constraints (Counter App)

```markdown
## Platform Constraints
- iOS 14+
- Android 28+
- iPhone only (no tablet optimization)

## Performance Constraints
- Cold start: < 2 seconds
- App size: < 10 MB
- Memory: < 50 MB

## Storage Constraints
- Counter stored in local file
- No database needed
- File size < 1 KB

## Offline Capability
- Full offline support
- No network required

## Team Constraints
- 1 Flutter developer
- 2 weeks to ship

## Budget Constraints
- Free tier services only
- No commercial dependencies
```

---

## Using These Constraints

### For Developers
- Reference these constraints when making design decisions
- If a feature violates constraints, flag it for product review
- Update constraints if decisions change

### For AI (Claude Code)
- These are hard limits, not suggestions
- Architecture decisions must respect these constraints
- If architecture can't meet constraints, report blocking issue
- Performance budgets are enforced by automated hooks

### Before Building
Check these constraints to understand:
- What platforms to support
- What performance is acceptable
- What data needs encryption
- What compliance is required
- What resources are available

---

## Related Documents
- **[prd.md](prd.md)** — Links to this document
- **[performance_budget.md](performance_budget.md)** — Detailed performance metrics
- **[non_goals.md](non_goals.md)** — Explicit constraints on what NOT to build

---

**Remember:** These constraints shape the entire architecture. Violating them will require human decision to change. Clear constraints = better AI decisions.

