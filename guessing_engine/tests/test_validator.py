# test_validator.py: tests the input validation logic for the game

# This test module is designed to test the validateGuess function from the validator module. It checks that a valid guess is accepted and that each kind of bad input such as text that is not a string, an empty string, text that is too long, a negative number, a decimal number or a number out of range is rejected with the right error message.

# TODO: add Doxygen-style comments to this module "test_validator.py".
# TODO: split testValidateGuess into one test per case using pytest.mark.parametrize so one failing case does not hide the others.
# TODO: add boundary tests for "1", "100" and "101", plus input exactly maxInputLength characters long.
# TODO: add tests for surrounding whitespace ("  50  "), a leading plus sign ("+5"), words ("five"), symbols ("5!") and non-ASCII digits.
# TODO: add tests for a custom range once validateGuess accepts minimum and maximum values.

# Import the validateGuess function and the maxInputLength constant from the validator module [1].

from engine.validator import validateGuess, maxInputLength # [1]

# This function tests the validateGuess function with a range of inputs. It checks a valid input [1], a non-string input [2], an empty string [3], an input that is too long [4], a negative number [5], a decimal number [6] and a number that is out of range [7]. For each one it checks the ok, value and message attributes of the result to make sure the validator gives the right answer.

def testValidateGuess():

    """ A function to test the validateGuess function with various input cases. """

    # [1] Test a valid input string of "50". The result should be ok with a value of 50 and no error message.

    result = validateGuess("50")
    assert result.ok == True, "Valid input should return ok=True"
    assert result.value == 50, "Valid input should return the correct value"
    assert result.message is None, "Valid input should not return an error message"

    # [2] Test a non-string input by passing in the integer 50 instead of text. The result should not be ok with no value and the not a text string error message.

    result = validateGuess(50)
    assert result.ok == False, "Non-string input should return ok=False"
    assert result.value is None, "Non-string input should not return a value"
    assert result.message == "Input is not a text string.", "Non-string input should return the correct error message"

    # [3] Test an empty string. The result should not be ok with no value and the empty input error message.

    result = validateGuess("")
    assert result.ok == False, "Empty string should return ok=False"
    assert result.value is None, "Empty string should not return a value"
    assert result.message == "Input is empty.", "Empty string should return the correct error message"

    # [4] Test an input that is too long by making a string of 11 characters which is one more than maxInputLength. The result should not be ok with no value and the too long error message.

    longInput = "1" * 11
    result = validateGuess(longInput)
    assert result.ok == False, "Too long input should return ok=False"
    assert result.value is None, "Too long input should not return a value"
    assert result.message == f"Input is too long. Maximum length is {maxInputLength} characters.", "Too long input should return the correct error message"

    # [5] Test a negative number. The result should not be ok with no value and the negative number error message.

    result = validateGuess("-5")
    assert result.ok == False, "Negative number should return ok=False"
    assert result.value is None, "Negative number should not return a value"
    assert result.message == "Input cannot be negative.", "Negative number should return the correct error message"

    # [6] Test a decimal number. The result should not be ok with no value and the decimal number error message.

    result = validateGuess("5.5")
    assert result.ok == False, "Decimal number should return ok=False"
    assert result.value is None, "Decimal number should not return a value"
    assert result.message == "Input cannot be a decimal number.", "Decimal number should return the correct error message"

    # [7] Test a number that is out of range by passing in 0 which is below the lowest allowed number. The result should not be ok with no value and the out of range error message.

    result = validateGuess("0")
    assert result.ok == False, "Out of range should return ok=False"
    assert result.value is None, "Out of range should not return a value"
    assert result.message == "Input is out of range. Please enter a whole number between 1 and 100.", "Out of range should return the correct error message"
