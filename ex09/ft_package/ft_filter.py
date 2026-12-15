def ft_filter(function, iterable):
    """filter(function or None, iterable) --> filter object

Return an iterator yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true."""
    if function:
        result = [x for x in iterable if function(x)]
    else:
        result = [x for x in iterable if x]
    return iter(result)
