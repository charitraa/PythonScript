"""
Random Decision Maker

This script helps you make choices when you're stuck. You can add a list of
options, and the script will randomly pick one for you. It also supports
giving options different weights (probabilities) so some are favored over others,
and includes a fun countdown animation to build suspense!
"""

import random
import time
sys_import_check = True  # Just standard library, no pip install needed.


def make_decision(options, weights=None):
    """
    Randomly selects an option from a list of choices.
    
    Parameters:
    - options (list): A list of strings representing the choices.
    - weights (list, optional): A list of numbers representing the relative 
      weight/probability of each option. Defaults to None (equal weights).
      
    Returns:
    - str: The winning choice.
    """
    if not options:
        raise ValueError("The options list cannot be empty.")
    
    # random.choices returns a list, so we take the first element [0]
    # weights parameter allows biasing the random selection if provided
    selected = random.choices(options, weights=weights, k=1)[0]
    return selected


def dramatic_reveal(winning_choice):
    """
    Builds suspense with a short countdown before revealing the choice.
    """
    print("\nConsulting the digital oracle...")
    
    # Simple countdown loop for suspense
    for i in range(3, 0, -1):
        print(f"{i}...")
        time.sleep(0.5)
        
    print("\n" + "=" * 40)
    print(f"🎉 THE DECISION IS: {winning_choice.upper()} 🎉")
    print("=" * 40 + "\n")


if __name__ == "__main__":
    # Example 1: Simple equal-chance decision
    print("--- Example 1: What to have for lunch? ---")
    lunch_options = ["Pizza", "Tacos", "Sushi", "Salad", "Burger"]
    
    print(f"Options available: {', '.join(lunch_options)}")
    chosen_lunch = make_decision(lunch_options)
    dramatic_reveal(chosen_lunch)
    
    # Example 2: Weighted decision (chores around the house)
    print("--- Example 2: Weighted Chore Assignment ---")
    chores = ["Wash Dishes", "Take out Trash", "Vacuum Living Room"]
    
    # Let's say "Vacuum" is much more likely to be picked for testing purposes,
    # or you can weight it based on difficulty. 
    # Weights: [Dish weight, Trash weight, Vacuum weight]
    chore_weights = [1, 1, 5] 
    
    print(f"Chores: {chores}")
    print(f"(Note: Vacuuming has a higher weight in this draw!)")
    
    chosen_chore = make_decision(chores, weights=chore_weights)
    dramatic_reveal(chosen_chore)
