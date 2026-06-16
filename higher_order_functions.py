###################################
# Higher-order functions
###################################

def conditional_map(predicate, if_func, else_func, L):
    '''
    Returns a new list R where each element in R is if_func(element) if predicate(element)
    returns True, and else_func(element) otherwise.

    :param predicate: function that takes an element and returns True/False
    :param if_func: function to apply to elements where predicate returns True
    :param else_func: function to apply to elements where predicate returns False
    :param L: list of elements
    :return R: list of results
    '''
    return [if_func(element) if predicate(element) else else_func(element) for element in L]


def compose_map(func_1, func_2, L):
    """
    Returns a new list R where each element in R is func_2(func_1(i)) for the
    corresponding element i in L.

    :param func_1: first function to apply
    :param func_2: second function to apply
    :param L: list of elements
    :return R: list of results
    """
    return [func_2(func_1(element)) for element in L]


def compose(func_1, func_2):
    """
    Returns a new function that computes func_1(func_2(i)).

    :param func_1: outer function
    :param func_2: inner function
    :return: composed function
    """
    def ret_fun(i):
        return func_1(func_2(i))
    return ret_fun


def repeater(fun, num_repeats):
    """
    Returns a function that applies each function in fun a corresponding
    number of times from num_repeats, sequentially.

    :param fun: list of functions
    :param num_repeats: list of ints
    :return: composed repeated function
    """
    def ret_fun(x):
        result = x
        for func, repeats in zip(fun, num_repeats):
            for _ in range(repeats):
                result = func(result)
        return result
    return ret_fun


#############################################
# 1D Convolution via stencil
#############################################

def stencil(data, f, width):
    """
    Apply a sliding-window function f over list data.

    Output length = len(data) - width + 1

    :param data: input list
    :param f: function accepting a sublist of length width
    :param width: window width
    :return: list of results
    """
    return [f(data[i:i + width]) for i in range(len(data) - width + 1)]


def create_box(box):
    """
    Create a box filter (FIR kernel) as a closure.

    Computes discrete convolution: sum(L[i] * box[len(box)-1-i])

    :param box: list of filter coefficients
    :return: (box_filter function, len(box))
    """
    def box_filter(L):
        if len(L) != len(box):
            print("Calling box filter with the wrong length list. Expected length of list should be {}.".format(len(box)))
            return 0
        return sum(L[i] * box[len(box) - 1 - i] for i in range(len(box)))
    return box_filter, len(box)


if __name__ == '__main__':
    double = lambda x: x * 2
    inc    = lambda x: x + 1
    f = compose(double, inc)
    print("compose(double, inc)(3) =", f(3))  # 8

    box_filter, width = create_box([1/3, 1/3, 1/3])
    print("moving average:", stencil([1, 2, 9, 4, 5], box_filter, width))
