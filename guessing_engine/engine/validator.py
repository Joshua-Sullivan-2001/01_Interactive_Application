# validator.py: checks that typed text is a whole number from 1 to 100

# This module script is responsible for validating user input in the guessing game. It ensures that the input is a whole number between 1 and 100 inclusive. The module defines a class to hold the result of the validation process, including whether the input is valid, the value of the input and any error message. It also provides a function to validate the user's guess input.

# TODO: add Doxygen-style comments to this module "validator.py".
# TODO: simplify the validation by combining the overlapping checks or using a single regular expression for a valid whole number.
# TODO: pass the minimum and maximum values into validateGuess instead of using the globals so the range can be set from config.json or command-line arguments.
# TODO: work out maxInputLength from the number of digits in maxValue instead of hard-coding it.
# TODO: make the error messages friendlier and suggest valid input, for example saying whether an out of range number was too low or too high.
# TODO: decide whether a leading plus sign such as "+5" should be accepted. It is currently refused as not a number.
# TODO: rename validationResult to ValidationResult and turn it into a dataclass or NamedTuple.
# TODO: move the initials check from askValidInitials in main.py into this module so all input checks are in one place and can be tested.
# TODO: add support for other input formats such as spelled-out numbers ("fifty") or Roman numerals, with clear error messages for unsupported formats.

# Global variables for validation parameters. minValue [1] and maxValue [2] define the valid range of whole numbers, while maxInputLength [3] defines the maximum length of the input string. These variables are used throughout the validation process to ensure that user input meets the specified criteria.

minValue = 1 # [1]
maxValue = 100 # [2]
maxInputLength = 10 # [3]

# Error messages for invalid input. notATextMessage [1] is used when the input is not a string, emptyMessage [2] is used for empty input, messageTooLong [3] is used when the input exceeds the maximum length, noNegativeNumbersMessage [4] is used for negative input, noDecimalNumbersMessage [5] is used for decimal input, notANumberMessage [6] is used for non-numeric input and outOfRangeMessage [7] is used when the input is outside the valid range.

notATextMessage = "Input is not a text string." # [1]
emptyMessage = "Input is empty." # [2]
messageTooLong = f"Input is too long. Maximum length is {maxInputLength} characters." # [3]
noNegativeNumbersMessage = "Input cannot be negative." # [4]
noDecimalNumbersMessage = "Input cannot be a decimal number." # [5]
notANumberMessage = "Input is not a number." # [6]
outOfRangeMessage = f"Input is out of range. Please enter a whole number between {minValue} and {maxValue}." # [7] 

# The validationResult class is used to hold the result of the validation process. It contains three attributes: ok, value and message. The ok attribute is a boolean indicating whether the input is valid, the value attribute holds the value of the input if it is valid and the message attribute contains an error message if the input is invalid.

class validationResult:
    
    """ A class to hold the result of the validation process including whether the input is valid, the value of the input and any error message. """

    # The function creates a validationResult object with the specified parameters. The ok parameter is a boolean indicating whether the input is valid, the value parameter holds the value of the input if it is valid and the message parameter contains an error message if the input is invalid [1].
    
    def __init__(self, ok, value, message):
        
        """ A function to create a validationResult object with the specified parameters."""

        # [1] Initialize the validationResult object with the specified parameters. The ok parameter is a boolean indicating whether the input is valid, the value parameter holds the value of the input if it is valid and the message parameter contains an error message if the input is invalid.
        
        self.ok = ok 
        self.value = value 
        self.message = message

# This function creates a validationResult object for an invalid input with the specified error message. It sets the ok attribute to False, the value attribute to None and the message attribute to the provided error message. This function is used to standardize the creation of validationResult objects for invalid inputs.

def outputError(message):
    
    """ A function to create a validationResult object for an invalid input with the specified error message. """

    # [1] Return a validationResult object indicating invalid input with the specified error message. The ok attribute is set to False, the value attribute is set to None and the message attribute contains the provided error message.
    
    return validationResult(False, None, message)

# This function validates the user's guess input ensuring it is a whole number between 1 and 100. It first checks if the input is a string [1] then cleans the input by removing leading and trailing whitespace [2]. It checks if the cleaned input is empty [3], exceeds the maximum allowed length [4], contains a decimal point [5], contains only digits (after removing any leading minus signs) [6] or contains a decimal point [7]. It also checks if the cleaned input is a valid whole number by attempting to convert it to an integer [8]. If it fails it returns an error message [9]. It then checks if the converted integer value is negative [10] or outside the valid range defined by minValue and maxValue [11]. If all checks pass it returns a validationResult object indicating that the input is valid [12].

def validateGuess(inputText):
    
    """A function to validate the user's guess input ensuring it is a whole number between 1 and 100."""

    # [1] Check if the input is not a string. If the input is not a string return an error message indicating that the input is not valid text.

    if type(inputText) is not str:
        return outputError(notATextMessage)

    # [2] Clean the input by removing leading and trailing whitespace. This step ensures that any extra spaces around the input do not affect the validation process. The cleaned input is then used for further validation checks.

    cleanedInput = inputText.strip()

    # [3] Check if the cleaned input is empty. If the input is empty after removing whitespace return an error message indicating that the input cannot be empty.

    if len(cleanedInput) == 0:
        return outputError(emptyMessage)

    # [4] Check if the cleaned input exceeds the maximum allowed length. If the input is too long return an error message indicating that the input exceeds the maximum length.

    if len(cleanedInput) > maxInputLength:
        return outputError(messageTooLong)

    # [5] Check if the cleaned input contains a decimal point. If it does return an error message indicating that decimal numbers are not allowed.

    if "." in cleanedInput:
        return outputError(noDecimalNumbersMessage)

    # [6] Check if the cleaned input contains only digits (after removing any leading minus signs). This step ensures that the input is a valid whole number. If the input contains any non-digit characters return an error message indicating that the input is not a valid number.

    digitsOnly = cleanedInput.lstrip("-")
    
    # [7] Check if the cleaned input contains only digits and is ASCII. If the input contains any letters or symbols return an error message indicating that the input is not a valid number.
    
    if digitsOnly.isdigit() == False or digitsOnly.isascii() == False: 
        return outputError(notANumberMessage) 

    # [8] Check if the cleaned input is a valid whole number by attempting to convert it to an integer. If the conversion fails return an error message indicating that the input is not a valid number.

    try: 
        value = int(cleanedInput)
    
    # [9] If the conversion fails catch the ValueError exception and return an error message indicating that the input is not a valid number.
    
    except ValueError:
        return outputError(notANumberMessage)

    # [10] If the converted integer value is negative return an error message indicating that negative numbers are not allowed. This check ensures that the input is a non-negative whole number.

    if value < 0:
        return outputError(noNegativeNumbersMessage)

    # [11] If the converted integer value is outside the valid range defined by minValue and maxValue return an error message indicating that the input is out of range. This check ensures that the input falls within the specified bounds for valid guesses.

    if value < minValue or value > maxValue:
        return outputError(outOfRangeMessage)

    # [12] Return a validationResult object indicating that the input is valid. The ok attribute is set to True, the value attribute holds the valid integer value and the message attribute is set to None since there are no errors.

    return validationResult(True, value, None)
