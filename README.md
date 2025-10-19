# Dual Universe Recipe Time Updater

A Python script to modify time values and quantities in Dual Universe recipes.yaml files, making crafting faster while maintaining game balance.

## 🎮 What This Does

This tool helps Dual Universe players optimize their crafting experience by:

- **Reducing recipe times** - Make crafting faster
- **Balancing resource consumption** - Adjust input quantities to maintain balance
- **Preserving game mechanics** - Respects refiner recipes and prevents crashes
- **Creating backups** - Always backs up your original files

## 🚀 Features

- ✅ **Smart Recipe Detection**: Automatically handles refiner vs. regular recipes
- ✅ **Safety Clamping**: Prevents invalid values that could crash the game
- ✅ **Automatic Backups**: Creates timestamped backups before making changes
- ✅ **Interactive Interface**: User-friendly command-line prompts
- ✅ **Preserves Formatting**: Maintains original YAML structure and indentation

## 📋 Requirements

- Python 3.6 or higher
- No external dependencies required
- Dual Universe recipes.yaml file

## 🛠️ Installation

1. **Clone this repository:**

   ```bash
   git clone https://github.com/yourusername/du-recipe-time-updater.git
   cd du-recipe-time-updater
   ```

2. **Make the script executable:**

   ```bash
   chmod +x recipe_time_updater.py
   ```

3. **Place your recipes.yaml file in the same directory**

## 🎯 Usage

### Basic Usage (Time Only)

```bash
python3 recipe_time_updater.py
```

When prompted:

1. **File path**: Enter path to your recipes.yaml (or press Enter for default)
2. **Time divisor**: Enter number to divide times by (e.g., 10 for 10x faster)
3. **Quantity divisor**: Press Enter to skip quantity changes

### Advanced Usage (Time + Quantities)

```bash
python3 recipe_time_updater.py
```

When prompted:

1. **File path**: Enter path to your recipes.yaml
2. **Time divisor**: Enter number to divide times by (e.g., 10)
3. **Quantity divisor**: Enter number to divide quantities by (e.g., 5)

## 📊 Examples

### Example 1: Time Only (10x faster)

- Original: `time: 60` → New: `time: 6`
- Original: `time: 3600` → New: `time: 360`

### Example 2: Time + Quantities (Balanced)

- Original: `time: 60`, `GlassProduct: 100` → New: `time: 6`, `GlassProduct: 20`
- Time: 10x faster, Resources: 5x less consumption

## 🔧 How It Works

### Recipe Types

The script intelligently handles two types of recipes:

#### 🏭 Refiner Recipes (`nanocraftable: true`)

- **Time**: ✅ Can be reduced safely
- **Quantities**: ❌ Never modified (preserves game mechanics)
- **Examples**: Ore processing, pure material creation

#### 🔨 Regular Recipes (`nanocraftable: false`)

- **Time**: ✅ Can be reduced safely
- **Quantities**: ✅ Can be reduced safely
- **Examples**: Component crafting, ship parts, tools

### Safety Features

- **Time Clamping**: Minimum time of 2 seconds
- **Quantity Clamping**: Minimum quantity of 1
- **Integer Division**: No decimal values
- **Automatic Backups**: Original files are preserved

## ⚠️ Important Notes

1. **Always backup your original files** - The script creates automatic backups, but manual backups are recommended
2. **Test on a copy first** - Try the script on a test file before using on your main recipes
3. **Refiner recipes are protected** - Their quantities are never modified to prevent crashes
4. **Start with small divisors** - Test with divisors like 2-5 before using larger values

## 🐛 Troubleshooting

### Game Crashes

- **Cause**: Modified refiner recipe quantities
- **Solution**: Use the updated script that protects refiner recipes

### Invalid Values

- **Cause**: Divisor too large creating values < 1
- **Solution**: Script automatically clamps to minimum values

### File Not Found

- **Cause**: Incorrect file path
- **Solution**: Use absolute paths or place file in script directory

## 📁 File Structure

```
du-recipe-time-updater/
├── recipe_time_updater.py    # Main script
├── README.md                 # This file
├── LICENSE                   # License file
└── recipes.yaml             # Your recipes file (add this)
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

This tool modifies game files. Use at your own risk. Always backup your original files. The authors are not responsible for any issues caused by using this tool.

## 🎮 About Dual Universe

Dual Universe is a single-shard universe simulation MMORPG where players can create, explore, and trade in a persistent world. This tool helps optimize the crafting experience for players who want faster production times.

---

**Happy Crafting! 🚀**
