# Example Usage

This document shows examples of how to use the Dual Universe Recipe Time Updater.

## Example 1: Time Only (10x Faster Crafting)

**Input:**

```yaml
id: 604112
time: 60
nanocraftable: true
in:
  - GlassProduct: 1
  - led_1: 1
out:
  - laserchamber_1_xs: 1
```

**Command:**

```bash
python3 recipe_time_updater.py
# File path: recipes.yaml
# Time divisor: 10
# Quantity divisor: (press Enter to skip)
```

**Output:**

```yaml
id: 604112
time: 6
nanocraftable: true
in:
  - GlassProduct: 1
  - led_1: 1
out:
  - laserchamber_1_xs: 1
```

## Example 2: Time + Quantities (Balanced)

**Input:**

```yaml
id: 604121
time: 3600
nanocraftable: false
in:
  - GlassProduct: 1000
  - led_1: 500
out:
  - laserchamber_1_xl: 1
```

**Command:**

```bash
python3 recipe_time_updater.py
# File path: recipes.yaml
# Time divisor: 10
# Quantity divisor: 5
```

**Output:**

```yaml
id: 604121
time: 360
nanocraftable: false
in:
  - GlassProduct: 200
  - led_1: 100
out:
  - laserchamber_1_xl: 1
```

## Example 3: Refiner Recipe (Protected)

**Input:**

```yaml
id: 38633256
time: 10
nanocraftable: true
in:
  - AluminiumPure: 100
out:
  - hcAluminiumPanelMilitary: 10
```

**Command:**

```bash
python3 recipe_time_updater.py
# File path: recipes.yaml
# Time divisor: 5
# Quantity divisor: 2
```

**Output:**

```yaml
id: 38633256
time: 2
nanocraftable: true
in:
  - AluminiumPure: 100 # ← Quantities unchanged for refiner recipes
out:
  - hcAluminiumPanelMilitary: 10 # ← Quantities unchanged for refiner recipes
```

## Example 4: Clamping Protection

**Input:**

```yaml
id: 604113
time: 5
nanocraftable: false
in:
  - component_1: 2
  - component_2: 1
out:
  - LegacyTerritoryScanner: 1
```

**Command:**

```bash
python3 recipe_time_updater.py
# File path: recipes.yaml
# Time divisor: 10
# Quantity divisor: 5
```

**Output:**

```yaml
id: 604113
time: 2 # ← Clamped to minimum of 2
nanocraftable: false
in:
  - component_1: 1 # ← Clamped to minimum of 1
  - component_2: 1 # ← Clamped to minimum of 1
out:
  - LegacyTerritoryScanner: 1
```

## Recommended Settings

### For Faster Crafting (Time Only)

- **Time divisor**: 5-10
- **Quantity divisor**: Skip (press Enter)

### For Balanced Optimization

- **Time divisor**: 10
- **Quantity divisor**: 5-8

### For Maximum Speed

- **Time divisor**: 20
- **Quantity divisor**: 10

## Safety Tips

1. **Start small**: Test with divisors of 2-5 first
2. **Backup always**: The script creates backups, but manual backups are recommended
3. **Test on copies**: Try the script on a copy of your recipes file first
4. **Check results**: Verify the output looks correct before using in-game
