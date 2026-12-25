def estimate_tokens(text):
    return max(1, (len(text) + 3) // 4)


def calculate_usage(question, answer):
    input_tokens = estimate_tokens(question)
    output_tokens = estimate_tokens(answer)

    return {
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": input_tokens + output_tokens
    }


def calculate_cost(input_tokens, output_tokens):
    return 0.0