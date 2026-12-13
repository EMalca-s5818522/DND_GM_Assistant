import random

#List the kinds of sided dice we'll accept
SUPPORTED_DICE = (4, 6, 8, 10, 12, 20, 100)

#Function to roll a single die
def roll_dice(sides) :
    roll_result = random.randint(1, sides)
    return roll_result

#Expand that function to multipe dice
def roll_multiple(num_dice, sides) :
    roll_results = []
    for _ in range(num_dice) :
        roll_results.append(rolled_die(sides))
    dice_total = sum(
        die["result"]
        for die in roll_results
        )
    return roll_results, dice_total

#Organize dice and only keep however many desired highest or lowest rolls
def select_dice(mode, roll_results, keep_dice):
    if keep_dice < 1 or keep_dice > len(roll_results):
        raise ValueError("Dice ratio incorrect")
    forward_sort = sorted(roll_results, key=lambda die: die["result"])
    rev_sort = sorted(roll_results, key=lambda die: die["result"], reverse=True)
    if mode == "highest":
        selected_dice = rev_sort[0:keep_dice]
    elif mode == "lowest":
        selected_dice = forward_sort[0:keep_dice]
    else:
        raise ValueError("Please select either 'highest' or 'lowest' mode")
    selected_ids = {id(die) for die in selected_dice}
    for die in roll_results:
        die["kept"] = id(die) in selected_ids
    return selected_dice

#Create a library of your dice rolls
def rolled_die(sides) :
    die = {
        "result": roll_dice(sides),
        "sides": sides,
        "kept": True
        }
    return die

#Calculate the total results of kept dice in the rolled_die librarys
def calculate_kept_total(roll_results) :
    kept_total = 0
    for die in roll_results :
        if die["kept"] is True :
            kept_total = kept_total + die["result"]
    return kept_total

#Calculate the final total with the modifier
def calculate_final_total(kept_total, modifier=0) :
    return kept_total+modifier

#Ask for number of dice user would like to roll
num_dice = int(input("How many dice would you like to roll? "))
while num_dice <= 0 :
    num_dice = int(input("Please input a value greater than zero: "))

#Show list of available types of dice, ask user to pick one from the list
for index, sides in enumerate(SUPPORTED_DICE, start=1):
    print(f"{index}. d{sides}")
dice_sides_index = int(input("Please select the amount of sides you'd like to use from the list above: "))-1
while dice_sides_index <0 or dice_sides_index > len(SUPPORTED_DICE) :
    dice_sides_index = int(input("Please select a value between 1 and 7: "))

#Roll multiple dice and store results
roll_results, dice_total = roll_multiple(num_dice,SUPPORTED_DICE[dice_sides_index])

#Ask how many dice the user would like to keep out of the rolled dice
keep_dice_int = int(input(f"How many dice would you like to keep from this roll? Please select a number that is greater than 0 and less than or equal to {num_dice}: "))
while keep_dice_int <= 0 or keep_dice_int > num_dice :
    keep_dice_int = int(input(f"Please select a number that is greater than 0 and less than or equal to {num_dice}: "))
mode = ["highest", "lowest"]

#List mode options and ask user to choose one
for index, i in enumerate(mode, start=1):
    print(f"{index}. {i}")
mode_selection = int(input("Please select if you'd like to keep the highest or lowest rolls using the list above: "))-1
while mode_selection < 0 or mode_selection > 1 :
    mode_selection = int(input("Please type either 1 or 2: "))-1

#Ask for modifiers
modifier = int(input("Do you have any modifiers to add to this roll? (If none please input 0): "))

#Evaluate the rolled dice and keep only the highest/lowest dice of the kept dice amount, then calculate the total
kept_dice = select_dice(mode[mode_selection], roll_results, keep_dice_int)
kept_results = [die["result"] for die in kept_dice]
kept_total = calculate_kept_total(roll_results)
final_total=calculate_final_total(kept_total,modifier)

#Print results
print(f"We rolled {num_dice}d{SUPPORTED_DICE[dice_sides_index]}")
print(f"Original Dice Total: {dice_total}")
print(f"We kept the {keep_dice_int} {mode[mode_selection]} rolls") 
print(f"Kept Rolls: {sorted(kept_results)}")
print(f"Total of Kept Dice: {kept_total}")
print(f"Final Total With Modifier: {final_total}")