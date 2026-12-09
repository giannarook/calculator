"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
	"""Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """

	if operation != "add" and operation != "subtract" and operation != "multiply" and operation != "divide":
		return ("ERROR", "", "UNKNOWN_OPERATION")
	if a_text != "" and b_text != "":
		try:
			float(a_text)
			float(b_text)
		except ValueError:
			return ("ERROR", "", "INVALID_NUMBER")
	if a_text == "" or b_text == "":
		return ("ERROR", "", "INVALID_NUMBER")
	if float(b_text) == 0:
		return ("ERROR", "", "DIVISION_BY_ZERO")

	if (operation == "add"):
		return ("OK", add(float(a_text), float(b_text)), "")
	elif (operation == "subtract"):
		return ("OK", subtract(float(a_text), float(b_text)), "")
	elif (operation == "multiply"):
		return ("OK", multiply(float(a_text), float(b_text)), "")
	elif (operation == "divide"):
		return ("OK", divide(float(a_text), float(b_text)), "")  


