def check_balance(s):
    """
    Checks whether brackets in the string s are balanced.
    Returns "Ok - C" if balanced, where C is the number of bracket pairs.
    Otherwise returns "Match error at position X" where X is the index
    of the character that caused the imbalance.
    """
    stack = Stack()               # the given Stack class
    stack_size = 0                # manual counter for stack size
    pairs = {')': '(', ']': '[', '}': '{'}
    opening = set('([{')
    count = 0

    for i, ch in enumerate(s):
        if ch in opening:
            stack.push((ch, i))   # store both character and its index
            stack_size += 1
        elif ch in pairs:
            # if stack is empty, closing bracket without opening
            if stack_size == 0:
                return f"Match error at position {i}"
            top_ch, _ = stack.pop()
            stack_size -= 1
            if top_ch != pairs[ch]:
                return f"Match error at position {i}"
            count += 1
        # other characters are ignored

    # After processing all characters, any remaining openings are errors
    if stack_size > 0:
        # Find the smallest index among all unmatched opening brackets
        indices = []
        while stack_size > 0:
            _, idx = stack.pop()
            indices.append(idx)
            stack_size -= 1
        first_unmatched = min(indices)
        return f"Match error at position {first_unmatched}"

    return f"Ok - {count}"