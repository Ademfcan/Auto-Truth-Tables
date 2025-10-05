import sys
import itertools
from string import Template

from calculator import CalculatorBuilder

# Define the calculator with logical operators and constants

def create_calculator():
    builder = CalculatorBuilder()
    builder.addBinaryOperator('or', 0, lambda x, y: int(x) or int(y))
    builder.addBinaryOperator('and', 1, lambda x, y: int(x) and int(y))
    builder.addBinaryOperator('implies', -1, lambda x, y: not int(x) or int(y))


    builder.addUnaryOperator('not', lambda x: int(not int(x)))
    builder.addUnaryOperator('neg', lambda x: -int(x))

    builder.addConstant('true', 1)
    builder.addConstant('false', 0)

    return builder.build()


def create_template(s):
    variables = []
    tokens = calculator.tokenize_input_string(s)

    for i, token in enumerate(tokens):
        if len(token) == 1 and token in VALID_CHARS:
            tokens[i] = f'${{{token}}}'
            variables.append(token)

        elif len(token) == 3 and token.startswith(calculator.openSeparator) and token.endswith(calculator.closeSeparator):
            if token[1] not in VALID_CHARS:
                raise ValueError(f"Invalid variable name in token: {token}")
            
            var = token[1]
            tokens[i] = f'(${{{var}}})'
            variables.append(var)
        
    template_string = ' '.join(tokens)
    return Template(template_string), variables

VALID_CHARS = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'


if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Please provide an input string as a command line argument.\nExample: python generator.py 'x or y'")
        sys.exit(1)
    else:
        input_string = sys.argv[1]

        calculator = create_calculator()
        
        template, variables = create_template(input_string)
        
        outputs = []
        # go over all combinations of variables being true or false
        for values in itertools.product(["true", "false"], repeat=len(variables)):
            output = calculator.calculate(template.substitute(dict(zip(variables, values))))
            outputs.append(str(bool(output)))

        # Print truth table header
        print(f"\nTruth Table for: {input_string}")
        print("=" * (len(input_string) + 18))
        
        # Create header row
        header = " | ".join(f"{var:>5}" for var in variables) + " | result"
        print(header)
        print("-" * len(header))
        
        # Print each row of the truth table
        for values in itertools.product(["true", "false"], repeat=len(variables)):
            output = outputs.pop(0)
            # Convert true/false to T/F for cleaner display
            display_values = [v[0].upper() for v in values]  # T or F
            row = " | ".join(f"{val:>5}" for val in display_values) + f" | {output}"
            print(row)
