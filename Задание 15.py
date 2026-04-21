def pre_process(a=0.97):
    def decorator(func):
        def wrapper(s):
            new_s = [s[0]]

            for i in range(1, len(s)):
                value = s[i] - a * s[i - 1]
                new_s.append(value)

            return func(new_s)
        return wrapper
    return decorator


@pre_process(a=0.93)
def plot_signal(s):
    for sample in s:
        print(sample)


plot_signal([1, 2, 3, 4, 5])