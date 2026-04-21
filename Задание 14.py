def non_empty(func):
    def wrapper():
        result = func()
        new_result = []

        for item in result:
            if item is not None and item != "":
                new_result.append(item)

        return new_result
    return wrapper


@non_empty
def get_pages():
    return ['chapter1', '', 'contents', '', 'line1', None]


print(get_pages())