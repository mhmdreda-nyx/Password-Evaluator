import string

def evaluate_password(password):
    # Boolean flag variables corresponding to each rule (criteria)
    booleanFlag1 = False  # Rule 1
    booleanFlag2 = False  # Rule 2
    booleanFlag3 = False  # Rule 3
    booleanFlag4 = False  # Rule 4

    # Criteria checks
    '''
    # ToDo:
    # Code for at least three rule (criteria) evaluate a given password for its security strength.
    # For each criteria, check the desired condition and save the status in the corresponding boolean flag variable. 
    # You can use Python's built-in functions and modules for help. 
    '''

    # YOUR CODE GOES HERE
    
    #Chech Rule 1
    passLen = int(len(password))
    if passLen >= 12:
        booleanFlag1 = True


    #Check Rule 2
    ifUpper = False
    ifLower = False 
    for char in password:
        if char.isupper():
            ifUpper = True
        elif char.islower():
            ifLower = True
        if ifUpper and ifLower:
            booleanFlag2 = True
            break


    #Check Rule 3
    for char in password:
        if not char.isalnum() and not char.isspace():
            booleanFlag3 = True
            break


    #Check Rule 4
    for char in password:
        if char.isdigit():
            booleanFlag4 = True
            break



    # Evaluate the final result using logical AND between flags
    if booleanFlag1 and booleanFlag2 and booleanFlag3 and booleanFlag4:
        return "Compliant"
    
        '''
    # ToDo:
    # Update the message in the if conditions below    
    '''
    else:
        non_compliant_message = "Non-compliant.\n The given password did not pass the following criteria:"
        if not booleanFlag1:
            non_compliant_message += "\n  - The password string should be 12 characters."
        if not booleanFlag2:
            non_compliant_message += "\n  - The password string should be mix of upper and lower characters."
        if not booleanFlag3:
            non_compliant_message += "\n  - The password string should be contain special characters."
        if not booleanFlag4:
            non_compliant_message += "\n  - The password string should be contain digits."
        return non_compliant_message


'''
# Do not change the code below
'''
# User input
password = input("Enter your password: ")
print(evaluate_password(password))