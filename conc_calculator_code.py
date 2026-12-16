"""01. Reagent Dilution Planner
Objective. Build a terminal-based tool that calculates how much stock solution and diluent are needed to prepare a
solution at a desired concentration and final volume.
Requirements
• Ask for the stock concentration, target concentration, and final volume.
• Reject non-positive values; handle a target concentration greater than or equal to the stock concentration.
• Calculate the stock and diluent volumes; display the result to 2 decimal places.
Minimum starting data
No fixed starting data required.
Concepts: input, float, conditionals, operators, strings"""



def stock_concentration():
    while True:
        stock = input("Insert your stock concentration in mg/ml ")
        try:
            stock = float(stock)
            if stock <= 0:
                print("The value of stock concentration MUST be greater than 0 mg/ml")
            else:
                break
        except ValueError:
            print("The value of stock concentration MUST be a number")

    return stock
def target_concentration(stock):
    while True:
        target = input("Insert your target concentration in mg/ml ")
        try:
            target = float(target)
            if target <= 0:
                print("The value of target concentration MUST be greater than 0 mg/ml")
            elif target > stock:
                print(f"The value of target concentration MUST be smaller than {stock} mg/ml")
            else:
                break
        except ValueError:
            print("The value of target concentration MUST be a number")

    return target
def desired_volume():
    while True:
        volume = input("Insert your target volume in ml ")
        try:
            volume = float(volume)
            if volume <= 0:
                print("Volume MUST be greater than 0 mg/ml")
            else:
                break
        except ValueError:
            print("Volume MUST be a number")

    return volume
def stock_volume_needed(init_conc, target_conc, fin_volume):
    volume = (fin_volume*target_conc)/init_conc
    volume = round(volume, 2)

    volume_of_solvent = fin_volume - volume

    return volume, volume_of_solvent

calculator_is_on = True
while calculator_is_on:
    init_conc = stock_concentration()
    target_conc = target_concentration(init_conc)
    fin_volume = desired_volume()
    stock_volume, solvent_volume = stock_volume_needed(init_conc, target_conc, fin_volume)

    print(f"Stock concentration is {init_conc} mg/ml")
    print(f"Target concentration is {target_conc} mg/ml")
    print(f"The final desired volume is {fin_volume} ml")
    if target_conc == init_conc:
        print(f"Your initial concentration matches the stock. You can use {fin_volume} ml of the stock")
    else:
        print(f"To obtain your solution you have to use {stock_volume} ml of stock and {solvent_volume} ml of solvent")

    while True:
        continue_or_not = input("Do you want to calculate something else? Type Y o N ").lower()
        if continue_or_not == 'n':
            print("Ok, thanks! goodbye!")
            calculator_is_on = False
            break
        elif continue_or_not == "y":
            break
        else:
            print("You have to type Y or N")
