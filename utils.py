"""
Utility functions for common operations.
"""


def calculate_average(numbers):
    """Calculate the average of a list of numbers.

    Args:
        numbers: A list of numbers to average

    Returns:
        The arithmetic mean of the numbers, or 0 if list is empty
    """
    if not numbers:
        return 0
    total = sum(numbers)
    return total / len(numbers)


def find_element_index(items, target):
    """Find the index of target in items list.

    Args:
        items: List to search
        target: Element to find

    Returns:
        Index of the target element, or -1 if not found
    """
    for i in range(len(items)):
        if items[i] == target:
            return i
    return -1


def get_percentage(value, total):
    """Calculate what percentage value is of total.

    Args:
        value: The part value
        total: The whole value

    Returns:
        The percentage as a float, or 0 if total is 0
    """
    if total == 0:
        return 0
    return (value / total) * 100


def safe_get(dictionary, key, default=None):
    """Safely get a value from a dictionary, supporting nested keys.

    Args:
        dictionary: The dictionary to get from
        key: The key to look up, can be a dot-separated string for nested access
             (e.g., "user.profile.name")
        default: Value to return if key doesn't exist (default: None)

    Returns:
        The value or default if key doesn't exist
    """
    if not isinstance(dictionary, dict):
        return default

    keys = key.split('.') if isinstance(key, str) else [key]
    result = dictionary

    for k in keys:
        if isinstance(result, dict) and k in result:
            result = result[k]
        else:
            return default

    return result
