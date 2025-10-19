#!/usr/bin/env python3
"""
Dual Universe Recipe Time Updater
A Python script to modify time values in recipes.yaml files.
Similar to the C# version but with Python.
"""

import os
import sys
import re
from pathlib import Path


def create_backup(file_path):
    """
    Create a backup copy of the original file.
    
    Args:
        file_path (str): Path to the original file
    
    Returns:
        str: Path to the backup file, or None if failed
    """
    try:
        import shutil
        from datetime import datetime
        
        # Create backup filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = f"{file_path}.backup_{timestamp}"
        
        # Copy the file
        shutil.copy2(file_path, backup_path)
        print(f"Backup created: {backup_path}")
        return backup_path
        
    except Exception as e:
        print(f"Warning: Could not create backup: {e}")
        return None


def update_recipe_times(file_path, time_divisor, quantity_divisor=None):
    """
    Update time values and quantities in a recipes.yaml file by dividing by the specified divisors.
    Ensures all time values are at least 2 and quantities are at least 1 to avoid game issues.
    
    Args:
        file_path (str): Path to the recipes.yaml file
        time_divisor (int): Number to divide time values by
        quantity_divisor (int, optional): Number to divide input/output quantities by
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        # Create backup first
        backup_path = create_backup(file_path)
        
        # Read all lines from the file
        with open(file_path, 'r', encoding='utf-8') as file:
            lines = file.readlines()
        
        updated_time_count = 0
        updated_quantity_count = 0
        time_clamped_count = 0
        quantity_clamped_count = 0
        
        # Track if we're in input section and if current recipe is refiner
        in_input_section = False
        is_refiner_recipe = False
        
        # Process each line
        for i, line in enumerate(lines):
            # Check if line contains "time:" at the beginning (with optional whitespace)
            if re.match(r'^\s*time:\s*\d+', line.strip()):
                # Extract the time value using regex
                match = re.search(r'time:\s*(\d+)', line)
                if match:
                    old_time = int(match.group(1))
                    new_time = old_time // time_divisor  # Integer division
                    
                    # Ensure minimum time of 2 to avoid game issues
                    if new_time < 2:
                        new_time = 2
                        time_clamped_count += 1
                    
                    # Replace the line with the new time value
                    # Preserve the original indentation
                    indent = len(line) - len(line.lstrip())
                    lines[i] = ' ' * indent + f'time: {new_time}\n'
                    updated_time_count += 1
            
            # Track if this is a refiner recipe
            elif line.strip() == 'nanocraftable: true':
                is_refiner_recipe = True
            elif line.strip() == 'nanocraftable: false':
                is_refiner_recipe = False
            
            # Track input/output sections
            elif line.strip() == 'in:':
                in_input_section = True
            elif line.strip() == 'out:':
                in_input_section = False
            
            # Only modify quantities in input section of non-refiner recipes
            elif quantity_divisor and in_input_section and not is_refiner_recipe and re.match(r'^\s*-\s+\w+:\s*\d+', line.strip()):
                # Extract the quantity value using regex
                match = re.search(r'(\w+):\s*(\d+)', line)
                if match:
                    item_name = match.group(1)
                    old_quantity = int(match.group(2))
                    new_quantity = old_quantity // quantity_divisor  # Integer division
                    
                    # Ensure minimum quantity of 1 to avoid game issues
                    if new_quantity < 1:
                        new_quantity = 1
                        quantity_clamped_count += 1
                    
                    # Replace the line with the new quantity value
                    # Preserve the original indentation and format
                    indent = len(line) - len(line.lstrip())
                    lines[i] = ' ' * indent + f'- {item_name}: {new_quantity}\n'
                    updated_quantity_count += 1
        
        # Write the updated content back to the file
        with open(file_path, 'w', encoding='utf-8') as file:
            file.writelines(lines)
        
        print(f"Successfully updated {updated_time_count} time values!")
        if time_clamped_count > 0:
            print(f"Note: {time_clamped_count} time values were clamped to minimum of 2 to avoid game issues.")
        
        if quantity_divisor:
            print(f"Successfully updated {updated_quantity_count} quantity values!")
            if quantity_clamped_count > 0:
                print(f"Note: {quantity_clamped_count} quantity values were clamped to minimum of 1 to avoid game issues.")
        
        return True
        
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        return False
    except Exception as e:
        print(f"Error processing file: {e}")
        return False


def main():
    """Main function to handle user input and execute the time update."""
    print("Dual Universe Recipe Time Updater")
    print("=" * 40)
    
    # Get file path from user
    default_path = "recipes.original.yaml"
    file_path = input(f"File path for recipes.yaml (default: {default_path}): ").strip()
    
    if not file_path:
        file_path = default_path
    
    # Check if file exists
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' not found.")
        return
    
    # Get time divisor from user
    while True:
        try:
            divisor_input = input("Amount of time to divide by (old time / {value} = new time): ").strip()
            if not divisor_input:
                print("Error: Divisor cannot be empty.")
                continue
            
            time_divisor = int(divisor_input)
            if time_divisor <= 0:
                print("Error: Divisor must be greater than 0.")
                continue
            
            break
        except ValueError:
            print("Error: Please enter a valid integer.")
            continue
    
    # Get quantity divisor from user (optional)
    quantity_divisor = None
    while True:
        try:
            qty_input = input("Amount to divide quantities by (optional, press Enter to skip): ").strip()
            if not qty_input:
                print("Skipping quantity updates.")
                break
            
            quantity_divisor = int(qty_input)
            if quantity_divisor <= 0:
                print("Error: Quantity divisor must be greater than 0.")
                continue
            
            break
        except ValueError:
            print("Error: Please enter a valid integer.")
            continue
    
    # Confirm the operation
    print(f"\nAbout to update time values in '{file_path}' by dividing by {time_divisor}")
    if quantity_divisor:
        print(f"About to update quantities by dividing by {quantity_divisor}")
    confirm = input("Continue? (y/N): ").strip().lower()
    
    if confirm not in ['y', 'yes']:
        print("Operation cancelled.")
        return
    
    # Perform the update
    print("\nUpdating recipe times and quantities...")
    if update_recipe_times(file_path, time_divisor, quantity_divisor):
        print("File updated successfully!")
    else:
        print("Failed to update file.")


if __name__ == "__main__":
    main()
