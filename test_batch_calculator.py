from calculator import add, subtract, multiply, divide
from batch_calculator import process_calculation

def test_process_calculation():
    assert process_calculation("add", "2", "3") == ("OK", 5.0, "")
    assert process_calculation("add", "2.5", "hello") == ("ERROR", "", "INVALID_NUMBER")
    assert process_calculation("subtract", "5", "3") == ("OK", 2.0, "")
    assert process_calculation("poop", "5", "7") == ("ERROR", "", "UNKNOWN_OPERATION")
    assert process_calculation("multiply", "2", "3") == ("OK", 6.0, "")
    assert process_calculation("multiply", "2", "three") == ("ERROR", "", "INVALID_NUMBER")
    assert process_calculation("divide", "6", "0") == ("ERROR", "", "DIVISION_BY_ZERO")
    assert process_calculation("divide", "6", "2") == ("OK", 3.0, "")