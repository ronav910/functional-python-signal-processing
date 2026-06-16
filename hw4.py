###################################
# Problem 1: Higher-order functions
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
    Returns a new list R where each element in R is fun2(fun1(i)) for the
    corresponding element i in L
    :param fun1: function
    :param fun2: function
    :param L: list
    :return R: list
    """
    return [func_2(func_1(element)) for element in L]

def compose(func_1, func_2):
    """
    Returns a new function ret_fun. ret_fun should take a single input i, and return
    fun1(fun2(i))
    :param fun1: function
    :param fun2: function
    :return ret_fun: function
    """
    def ret_fun(i):
        return func_1(func_2(i))

    return ret_fun

def repeater(fun, num_repeats):
    """
    Returns a new function ret_fun. This takes in a list of functions `funlist` and a list of integers `num_repeats`, 
    and returns a new function, `ret_fun`. The new function takes an input `x` and calls the 
    first function in `funlist` repeated a number of times equal to the first number 
    in the list `num_repeats`, and then calls the second function in `funlist` repeated 
    a number of times equal to the second number in the list `num_repeats`, continuing this
    pattern until the end of `funlist` is reached.
    :param fun: list of functions
    :param num_repeats: list of int
    :return ret_fun: function
    """
    def ret_fun(x):
        result = x
        for func, repeats in zip(fun, num_repeats):
            for _ in range(repeats):
                result = func(result)
        return result

    return ret_fun

#############################################
# Problem 2: Stencil and Box filter functions
#############################################

def stencil(data, f, width):
    """
    1) perform a stencil using the filter function f with 'width', on list data.
    2) return the resulting list output.
    3) note that if len(data) is k, len(output) would be k - width + 1.
    4) f will accept input a list of size 'width' and return a single number.

    :param data: list
    :param f: function
    :param width: int
    :return output: list
    """
    return [f(data[i:i+width]) for i in range(len(data) - width + 1)]


def create_box(box):
    """
    1) This function takes in a list, box.
    The box_filter function defined below accepts a list L of length len(box) and returns a simple
    convolution of it with the list, box.

    2) The meaning of this box filter is as follows:
    for each element of input list L, multiply L[i] by box[len(box) - 1  - i],
    sum the results of all of these multiplications and return the sum.

    3) For a box of length 3, box_filter(L) should return:
      (box[2] * L[0] + box[1] * L[1] + box[0] * L[2]),
      similarly, for a box of length 4, box_filter should return:
      (box[3] * L[0] + box[2] * L[1] + box[1] * L[2] + box[0] * L[3])

    The function create_box returns the box_filter function, as well as the length
    of the input list box

    :param box: list
    :return box_filter: function, len(box): int
    """
    def box_filter(L):
        if len(L) != len(box):
            print("Calling box filter with the wrong length list. Expected length of list should be {}.".format(len(box)))
            return 0
        return sum(L[i] * box[len(box) - 1 - i] for i in range(len(box)))

    return box_filter, len(box)

if __name__ == '__main__':
    # Quick demo
    double = lambda x: x * 2
    inc    = lambda x: x + 1
    f = compose(double, inc)
    print("compose(double, inc)(3) =", f(3))  # 8

    box_filter, width = create_box([1/3, 1/3, 1/3])
    print("moving average:", stencil([1, 2, 9, 4, 5], box_filter, width))
