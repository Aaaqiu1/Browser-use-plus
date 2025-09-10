def eliminate_left_recursion(grammar):
    non_terminals = sorted(grammar.keys())

    # Step 2: Replace indirect left recursion
    for i, A in enumerate(non_terminals):
        for j in range(i):
            B = non_terminals[j]
            new_productions = []
            for prod in grammar[A]:
                if prod.startswith(B):
                    for beta in grammar[B]:
                        new_productions.append(beta + prod[len(B):])
            for new_prod in new_productions:
                grammar[A].append(new_prod)

    # Step 3: Eliminate direct left recursion
    for A in non_terminals:
        alpha_prods = []
        beta_prods = []
        for prod in grammar[A]:
            if prod.startswith(A):
                alpha_prods.append(prod[len(A):])
            else:
                beta_prods.append(prod)

        if alpha_prods:
            A_prime = f"{A}'"
            grammar[A] = [f"{beta} {A_prime}" for beta in beta_prods]
            grammar[A_prime] = [f"{alpha} {A_prime}" for alpha in alpha_prods] + ["ε"]

    return grammar


def factor_out_common_prefixes(grammar):
    for A, productions in grammar.items():
        new_productions = []
        while productions:
            prod = productions.pop(0)
            common_prefix = None
            for other_prod in productions:
                prefix_len = 0
                while prefix_len < len(prod) and prefix_len < len(other_prod) and prod[prefix_len] == other_prod[
                    prefix_len]:
                    prefix_len += 1
                if prefix_len > 0:
                    common_prefix = prod[:prefix_len]
                    break

            if common_prefix:
                new_non_terminal = f"{A}'"
                new_productions.append(f"{common_prefix} {new_non_terminal}")
                suffixes = set([prod[prefix_len:] for prod in [prod, other_prod]])
                grammar[new_non_terminal] = list(suffixes)
                productions.remove(other_prod)
            else:
                new_productions.append(prod)

        grammar[A] = new_productions
    return grammar


def compute_first(grammar, terminals):
    first = {nt: set() for nt in grammar}
    changed = True

    while changed:
        changed = False
        for A, productions in grammar.items():
            for prod in productions:
                for symbol in prod.split():
                    if symbol in terminals:
                        if symbol not in first[A]:
                            first[A].add(symbol)
                            changed = True
                        break
                    elif symbol != "ε":
                        if first[symbol] - {"ε"} - first[A]:
                            first[A] |= first[symbol] - {"ε"}
                            changed = True
                        if "ε" not in first[symbol]:
                            break
                else:
                    if "ε" not in first[A]:
                        first[A].add("ε")
                        changed = True

    return first


def compute_follow(grammar, first, start_symbol):
    follow = {nt: set() for nt in grammar}
    follow[start_symbol].add("$")
    changed = True

    while changed:
        changed = False
        for A, productions in grammar.items():
            for prod in productions:
                symbols = prod.split()
                for i, B in enumerate(symbols):
                    if B in grammar:
                        if i + 1 < len(symbols):
                            follow_set = first[symbols[i + 1]] - {"ε"}
                        else:
                            follow_set = follow[A]

                        if "ε" in first[symbols[i + 1]]:
                            follow_set |= follow[A]

                        if follow_set - follow[B]:
                            follow[B] |= follow_set
                            changed = True

    return follow


def is_ll1(grammar, first, follow):
    for A, productions in grammar.items():
        for i, prod_i in enumerate(productions):
            for j, prod_j in enumerate(productions):
                if i != j:
                    if "ε" in first[prod_i] and "ε" in first[prod_j]:
                        if follow[A] & first[prod_i]:
                            return False
                    elif first[prod_i] & first[prod_j]:
                        return False
    return True


def construct_parse_table(grammar, first, follow):
    parse_table = {}
    for A, productions in grammar.items():
        parse_table[A] = {}
        for prod in productions:
            if "ε" in first[prod]:
                for symbol in follow[A]:
                    parse_table[A][symbol] = prod
            for symbol in first[prod]:
                if symbol != "ε":
                    parse_table[A][symbol] = prod
    return parse_table


def main():
    while True:
        print("请输入上下文无关文法（每行一个产生式，格式为：A -> B | C），输入 'exit' 退出程序:")
        input_str = input()

        if input_str.lower() == 'exit':
            break

        # Parse input
        grammar = {}
        terminals = set()
        non_terminals = set()
        lines = input_str.strip().split('\n')
        for line in lines:
            parts = line.split('->')
            lhs = parts[0].strip()
            rhs = [prod.strip() for prod in parts[1].split('|')]
            grammar[lhs] = rhs
            non_terminals.add(lhs)
            for prod in rhs:
                for symbol in prod.split():
                    if symbol not in non_terminals and symbol != "ε":
                        terminals.add(symbol)

        # Step 1: Eliminate left recursion
        grammar = eliminate_left_recursion(grammar)
        print("消去左递归后的文法:")
        for non_terminal, productions in grammar.items():
            print(f"{non_terminal} -> {' | '.join(productions)}")

        # Step 2: Factor out common prefixes
        grammar = factor_out_common_prefixes(grammar)
        print("\n提取左公共因子后的文法:")
        for non_terminal, productions in grammar.items():
            print(f"{non_terminal} -> {' | '.join(productions)}")

        # Step 3: Compute FIRST and FOLLOW sets
        first = compute_first(grammar, terminals)
        follow = compute_follow(grammar, first, list(grammar.keys())[0])
        print("\nFIRST集:")
        for non_terminal, first_set in first.items():
            print(f"FIRST({non_terminal}) = {first_set}")
        print("\nFOLLOW集:")
        for non_terminal, follow_set in follow.items():
            print(f"FOLLOW({non_terminal}) = {follow_set}")

        # Step 4: Check if the grammar is LL(1)
        is_ll1_result = is_ll1(grammar, first, follow)
        print(f"\n文法是否为LL(1)：{'是' if is_ll1_result else '否'}")

        # Step 5: Construct parse table
        parse_table = construct_parse_table(grammar, first, follow)
        print("\n预测分析表:")
        for non_terminal, table in parse_table.items():
            for terminal, production in table.items():
                print(f"{non_terminal}[{terminal}] = {production}")

        print("\n")


if __name__ == "__main__":
    main()