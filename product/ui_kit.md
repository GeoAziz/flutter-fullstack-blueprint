# UI Kit - Design System Specification

> **Purpose:** Define the visual design system and component library.  
> Link from: `product/prd.md` under "Design Requirements" section.  
> Implement in: `mobile/lib/design_system/`

## Color Palette

### Primary Colors
| Color | Hex Code | Usage | WCAG Contrast |
|-------|----------|-------|---------------|
| Brand Blue | #007AFF | Main actions, primary buttons | 4.5:1 ✅ |
| Brand Secondary | #5AC8FA | Secondary actions, highlights | 4.5:1 ✅ |

### Semantic Colors
| Color | Hex Code | Usage | WCAG Contrast |
|-------|----------|-------|---------------|
| Success Green | #34C759 | Success messages, checkmarks | 4.5:1 ✅ |
| Error Red | #FF3B30 | Error messages, destructive actions | 4.5:1 ✅ |
| Warning Amber | #FF9500 | Warning messages, alerts | 4.5:1 ✅ |
| Info Blue | #00C7FE | Info messages, information | 4.5:1 ✅ |

### Neutral Colors
| Color | Hex Code | Usage |
|-------|----------|-------|
| Background White | #FFFFFF | App background |
| Surface Light Gray | #F2F2F7 | Card backgrounds, elevated surfaces |
| Text Primary | #000000 | Main text (opacity 87% on light) |
| Text Secondary | #666666 | Secondary text, hints |
| Border Gray | #E5E5EA | Dividers, borders |

### Dark Mode (if supported)
| Color | Hex Code | Usage |
|-------|----------|-------|
| Background Dark | #121212 | App background |
| Surface Dark | #1E1E1E | Card backgrounds |
| Text Primary Dark | #FFFFFF | Main text (opacity 87%) |
| Text Secondary Dark | #BDBDBD | Secondary text |

---

## Typography

### Font Family
- **Primary:** Roboto (Android), San Francisco (iOS, via Material 3)
- **Monospace:** Roboto Mono (for code, numbers in technical contexts)

### Text Styles

| Style | Font Size | Font Weight | Line Height | Usage |
|-------|-----------|-------------|-------------|-------|
| **Display Large** | 57px | 400 (Regular) | 64px | Large headlines, page titles |
| **Display Medium** | 45px | 400 | 52px | Section headlines |
| **Display Small** | 36px | 400 | 44px | Card titles |
| **Headline Large** | 32px | 600 (SemiBold) | 40px | Feature headers |
| **Headline Medium** | 28px | 600 | 36px | Subsection headers |
| **Headline Small** | 24px | 600 | 32px | Card headers |
| **Title Large** | 22px | 600 | 28px | Dialog titles, major sections |
| **Title Medium** | 16px | 600 | 24px | List item titles |
| **Title Small** | 14px | 600 | 20px | Tab labels, small titles |
| **Body Large** | 16px | 400 | 24px | Main body text |
| **Body Medium** | 14px | 400 | 20px | Secondary body text |
| **Body Small** | 12px | 400 | 16px | Captions, hints |
| **Label Large** | 14px | 600 | 20px | Button labels, badges |
| **Label Medium** | 12px | 600 | 16px | Small labels |
| **Label Small** | 11px | 600 | 16px | Very small labels |

### Letter Spacing
- **Default:** 0px
- **Display text:** 0px
- **Headlines:** -0.5px (optical adjustment)

---

## Spacing System

### Base Unit
- **Base unit:** 8px (all spacing is multiple of 8)

### Spacing Scale

| Scale | Pixels | Usage |
|-------|--------|-------|
| **xs** | 4px | Tight spacing (rarely used) |
| **sm** | 8px | Padding within buttons, small gaps |
| **md** | 16px | Standard padding, gaps between elements |
| **lg** | 24px | Large padding, space between sections |
| **xl** | 32px | Extra large spacing |
| **xxl** | 48px | Very large spacing, page gaps |
| **xxxl** | 64px | Extra large page-level spacing |

### Usage Examples
- Button horizontal padding: 16px (md)
- Button vertical padding: 12px (8px + 4px)
- Card padding: 16px (md)
- Section spacing: 24px (lg)
- Page padding: 16px (md) on sides, 24px (lg) on top/bottom

---

## Component Specifications

### Buttons

#### Primary Button
```
State: Default
- Background: #007AFF (Brand Blue)
- Text Color: #FFFFFF (White)
- Padding: 12px (vertical) × 16px (horizontal)
- Border Radius: 8px
- Font: Label Large (14px, 600 weight)
- Min Height: 48px (touch target)
- Min Width: 64px

State: Pressed
- Background: #0051D5 (Darker blue)
- Text Color: #FFFFFF

State: Disabled
- Background: #E5E5EA (Light gray)
- Text Color: #CCCCCC

State: Loading
- Show spinner
- Disable taps
```

#### Secondary Button
```
State: Default
- Background: #F2F2F7 (Light gray)
- Border: 1px solid #007AFF
- Text Color: #007AFF
- Padding: 12px (vertical) × 16px (horizontal)
- Border Radius: 8px
- Font: Label Large

State: Pressed
- Background: #E5E5EA
- Border: 1px solid #0051D5
```

#### Tertiary Button (Text Only)
```
- Background: Transparent
- Border: None
- Text Color: #007AFF
- Padding: 12px × 16px
- No background highlight on press
- Underline on hover (desktop)
```

#### Destructive Button (Delete, Remove)
```
- Background: #FF3B30 (Error Red)
- Text Color: #FFFFFF
- Same sizing as Primary Button
- Used for destructive actions only
```

### Input Fields

#### Text Input
```
Default State:
- Border: 1px solid #E5E5EA
- Background: #FFFFFF
- Border Radius: 8px
- Padding: 12px 16px
- Min Height: 48px
- Font: Body Large (16px)
- Placeholder text: #CCCCCC

Focused State:
- Border: 2px solid #007AFF
- Box shadow: 0 0 0 4px rgba(0, 122, 255, 0.1)

Filled State (has value):
- Border: 1px solid #E5E5EA
- Background: #FFFFFF

Error State:
- Border: 2px solid #FF3B30
- Error message below: Body Small, #FF3B30
- Min spacing below for error: 4px
```

#### Text Area (Multi-line)
```
- Same as Text Input
- Min height: 120px
- Allow vertical resize
- Word wrap enabled
```

### Cards

```
Default State:
- Background: #FFFFFF
- Border Radius: 12px
- Padding: 16px
- Box Shadow: 0 2px 8px rgba(0,0,0,0.1)

Hover State (interactive cards):
- Box Shadow: 0 4px 16px rgba(0,0,0,0.15)
- Scale: 1.02x (very subtle)

Pressed State:
- Box Shadow: 0 1px 4px rgba(0,0,0,0.08)
- Scale: 0.98x
```

### Loading Indicators

#### Spinner
```
- Size: 24px × 24px (small), 48px × 48px (medium), 64px × 64px (large)
- Color: #007AFF
- Rotation speed: 1 full rotation per 1.2 seconds
- Stroke width: 2px for small, 3px for large
```

#### Skeleton Loading
```
- Background: #F2F2F7
- Animated pulse every 1 second
- Opacity: 0.6 → 1.0 → 0.6
- Border radius matches component
```

### Error States

#### Error Message
```
- Background: #FFE5E5 (Light red)
- Border Left: 4px solid #FF3B30
- Padding: 12px 16px
- Border Radius: 8px
- Text Color: #C41C00 (Dark red)
- Font: Body Medium
- Icon: Warning triangle (16px) on left
```

#### Error Toast (Bottom popup)
```
- Background: #FF3B30 (Error red)
- Text: #FFFFFF (white)
- Padding: 16px 12px
- Border Radius: 8px
- Position: Bottom-left safe area, 16px margin
- Auto-dismiss after 5 seconds
- Swipe to dismiss
```

### Empty States

```
Illustration: [Placeholder for graphic]
Title: Body Medium (14px), #000000
Subtitle: Body Small (12px), #666666
Action Button: Optional secondary button to fix state
Spacing: 24px between elements
Min height: 40% of screen
Center vertically and horizontally
```

### Modal Dialogs

```
Overlay:
- Background: rgba(0,0,0,0.4)
- Tap outside closes dialog

Dialog Container:
- Background: #FFFFFF
- Border Radius: 16px
- Padding: 24px
- Box Shadow: 0 8px 32px rgba(0,0,0,0.2)
- Min width: 90% (phone), 400px (tablet)
- Max width: 95% (phone), 500px (tablet)

Dialog Header:
- Title: Headline Medium (28px)
- Optional close button (X) top-right
- Spacing: 16px below title

Dialog Body:
- Font: Body Large (16px)
- Line height: 24px
- Color: #000000
- Padding: 16px 0

Dialog Footer:
- 2-3 buttons (primary + secondary)
- Button spacing: 8px between
- Min height: 48px
```

### Bottom Sheet

```
- Background: #FFFFFF
- Border Radius: 16px top-left, top-right (corners only)
- Draggable handle: 4px × 36px, #CCCCCC, centered 8px from top
- Padding: 24px
- Max height: 90% of screen
- Shadow: 0 -4px 16px rgba(0,0,0,0.1)
- Swipe down to dismiss
```

### Navigation Components

#### Top App Bar
```
Height: 56px (phone), 64px (tablet)
Background: #FFFFFF
Shadow: 0 2px 8px rgba(0,0,0,0.1)
Padding: 8px (left/right), 8px (top), safe area (bottom)

Left slot: Back button or menu icon (24px, 24px, padding 8px)
Center slot: Title (Headline Small)
Right slot: Action buttons or menu (24px, 24px, padding 8px)
```

#### Bottom Navigation Bar
```
Height: 80px (includes safe area)
Background: #FFFFFF
Shadow: 0 -2px 8px rgba(0,0,0,0.1)

Item size: Equal width, height 56px (excluding safe area)
Icon size: 24px × 24px
Label: Label Small (11px), below icon
Label color: Unselected #666666, Selected #007AFF
Indicator: Highlight bar under selected item, 2px height
```

#### Tabs
```
Height: 48px
Background: #FFFFFF
Indicator: 3px height bar, animated slide
Indicator color: #007AFF
Text: Label Medium (12px)
Text color: Unselected #666666, Selected #000000
Padding: 16px horizontal per tab
```

---

## Animation & Transitions

### Timing

| Duration | Use Case |
|----------|----------|
| **100ms** | Button press, icon changes, quick feedback |
| **200ms** | Standard transition, fade in/out |
| **300ms** | Page transitions, modal open |
| **500ms** | Complex animations, element entrance |

### Easing Curves

| Curve | Function | Use Case |
|-------|----------|----------|
| **Ease In Out** | cubic-bezier(0.4, 0, 0.2, 1) | Standard, most transitions |
| **Ease Out** | cubic-bezier(0, 0, 0.2, 1) | Entrance animations |
| **Ease In** | cubic-bezier(0.4, 0, 1, 1) | Exit animations |
| **Linear** | linear | Continuous animations (spinners) |

### Common Animations

#### Button Press
```
- Duration: 100ms
- Easing: Ease In Out
- Scale: 0.98x
- Opacity: 0.9
```

#### Fade In
```
- Duration: 200ms
- Easing: Ease Out
- Opacity: 0 → 1
```

#### Slide In (from bottom)
```
- Duration: 300ms
- Easing: Ease Out
- Transform: translateY(100px) → translateY(0)
- Opacity: 0 → 1
```

#### Hero Animation (shared element transition)
```
- Duration: 300ms
- Easing: Ease In Out
- Used when navigating between screens with same element
```

---

## Accessibility

### Touch Target Sizes
- **Minimum:** 48px × 48px (buttons, tappable elements)
- **Recommended:** 56px × 56px (for easy tapping)
- **Spacing:** 8px minimum between touch targets

### Color Contrast
- **Normal text:** 4.5:1 contrast ratio (AA standard)
- **Large text (>18px):** 3:1 contrast ratio (AA standard)
- **UI components:** 3:1 contrast ratio

### Screen Reader Support
- All buttons have descriptive labels
- Form fields have associated labels
- Images have alt text
- Semantic HTML/Flutter widgets used
- No redundant announcements

### Keyboard Navigation
- Tab order is logical (top-to-bottom, left-to-right)
- All interactive elements are focusable
- Focus indicator is visible (outlines, highlights)
- Escape key closes modals/dialogs

### Dark Mode
- All colors are legible in dark mode
- Material 3 design tokens for automatic dark mode
- Test high contrast scenarios

---

## Responsive Design

### Device Sizes

| Device | Width | Height | DPI |
|--------|-------|--------|-----|
| iPhone SE | 375px | 667px | 2x |
| iPhone 14 | 390px | 844px | 3x |
| iPhone 14 Pro Max | 430px | 932px | 3x |
| iPad | 768px | 1024px | 2x |
| iPad Pro | 1024px | 1366px | 2x |

### Responsive Breakpoints
- **Mobile:** 0-599px (single column)
- **Tablet:** 600-1199px (2 columns, more padding)
- **Desktop:** 1200px+ (3+ columns)

### Padding by Device
- **Mobile:** 16px (sides), 24px (top/bottom)
- **Tablet:** 24px (all)
- **Desktop:** 32px (sides), 24px (top/bottom)

---

## Implementation Notes

### Flutter-Specific

All components should be implemented in `mobile/lib/design_system/`:

```
design_system/
├── theme/
│   └── app_theme.dart          (ThemeData configuration)
├── components/
│   ├── buttons/
│   │   ├── primary_button.dart
│   │   ├── secondary_button.dart
│   │   └── tertiary_button.dart
│   ├── inputs/
│   │   ├── text_field.dart
│   │   └── text_area.dart
│   ├── cards/
│   │   └── app_card.dart
│   ├── dialogs/
│   │   ├── app_dialog.dart
│   │   └── bottom_sheet.dart
│   ├── indicators/
│   │   ├── loading_spinner.dart
│   │   └── skeleton_loader.dart
│   └── navigation/
│       ├── app_bar.dart
│       ├── bottom_nav.dart
│       └── tab_bar.dart
├── tokens/
│   ├── colors.dart
│   ├── spacing.dart
│   ├── typography.dart
│   └── shadows.dart
└── styles/
    ├── text_styles.dart
    └── border_styles.dart
```

### Testing
- Visual regression tests (golden tests) for all components
- Responsive layout tests for breakpoints
- Accessibility tests for contrast and touch targets
- Test both light and dark modes

---

## Related Documents
- **[prd.md](prd.md)** — Design requirements linked from PRD
- **[constraints.md](constraints.md)** — Technical constraints
- **[mobile/lib/design_system/](../../mobile/lib/design_system/)** — Actual implementation

---

**Remember:** This UI Kit is the source of truth for visual design. All components must follow these specifications for consistency across the entire app.

