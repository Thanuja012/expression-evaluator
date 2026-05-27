import math

class ExpressionEvaluator:

    def __init__(self):
        self.variables = {}

    # Operator precedence
    def precedence(self, op):

        if op in ('+', '-'):
            return 1
        if op in ('*', '/'):
            return 2
        if op == '^':
            return 3
        return 0

    # Convert infix to postfix
    def infix_to_postfix(self, expression):

        stack = []
        output = []

        tokens = expression.split()

        for token in tokens:

            if token.isnumeric() or token.isalpha():
                output.append(token)

            elif token == '(':
                stack.append(token)

            elif token == ')':

                while stack and stack[-1] != '(':
                    output.append(stack.pop())

                stack.pop()

            else:

                while stack and self.precedence(stack[-1]) >= self.precedence(token):
                    output.append(stack.pop())

                stack.append(token)

        while stack:
            output.append(stack.pop())

        return output

    # Evaluate postfix
    def evaluate_postfix(self, postfix):

        stack = []

        for token in postfix:

            if token.isnumeric():
                stack.append(float(token))

            elif token.isalpha():

                if token in self.variables:
                    stack.append(self.variables[token])
                else:
                    stack.append(0)

            else:

                b = stack.pop()
                a = stack.pop()

                if token == '+':
                    stack.append(a + b)

                elif token == '-':
                    stack.append(a - b)

                elif token == '*':
                    stack.append(a * b)

                elif token == '/':
                    stack.append(a / b)

                elif token == '^':
                    stack.append(a ** b)

        return stack[0]

    # Evaluate full expression
    def evaluate(self, expression):

        postfix = self.infix_to_postfix(expression)

        result = self.evaluate_postfix(postfix)

        return result


def main():

    evaluator = ExpressionEvaluator()

    while True:

        print("\nCommands:")
        print("1 -> Evaluate expression")
        print("2 -> Set variable")
        print("3 -> Exit")

        choice = input("Enter choice: ")

        if choice == "1":

            expr = input("Enter expression (space separated): ")

            result = evaluator.evaluate(expr)

            print("Result:", result)

        elif choice == "2":

            var = input("Variable name: ")
            val = float(input("Value: "))

            evaluator.variables[var] = val

            print("Variable stored")

        elif choice == "3":
            break

        else:
            print("Invalid option")


if __name__ == "__main__":
    main()