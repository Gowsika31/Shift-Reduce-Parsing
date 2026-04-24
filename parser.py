class ShiftReduceParser:
    def __init__(self, grammar, start_symbol):
        self.grammar = grammar
        self.start_symbol = start_symbol

    def parse(self, input_string):
        stack = []
        input_buffer = list(input_string) + ['$']

        print("\nStack\t\tInput\t\tAction")

        while True:
            action_taken = False

            # 🔹 Try REDUCE
            for lhs in self.grammar:
                for rhs in self.grammar[lhs]:
                    rhs_len = len(rhs)

                    if stack[-rhs_len:] == list(rhs):
                        # Reduce
                        stack = stack[:-rhs_len]
                        stack.append(lhs)
                        print(f"{''.join(stack)}\t\t{''.join(input_buffer)}\t\tREDUCE {lhs}->{rhs}")
                        action_taken = True
                        break
                if action_taken:
                    break

            # 🔹 ACCEPT condition
            if stack == [self.start_symbol] and input_buffer == ['$']:
                print(f"{''.join(stack)}\t\t$\t\tACCEPT")
                return True

            # 🔹 SHIFT if no reduce
            if not action_taken:
                if input_buffer:
                    stack.append(input_buffer.pop(0))
                    print(f"{''.join(stack)}\t\t{''.join(input_buffer)}\t\tSHIFT")
                else:
                    break

            # 🔹 Reject condition
            if not input_buffer and not action_taken:
                print("Rejected")
                return False


# 🔹 MAIN
if __name__ == "__main__":
    grammar = {
        "E": ["E+E", "E*E", "i"]
    }

    parser = ShiftReduceParser(grammar, "E")

    inp = input("Enter input string (e.g., i+i*i): ")
    parser.parse(inp)