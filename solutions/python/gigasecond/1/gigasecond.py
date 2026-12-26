"""Adding one gigasecond to current date"""
from datetime import datetime, timedelta

def add(moment):
    """
    Arguments:
        moment(datetime): the given datetime
    Returns:
        the datetime after adding one gigasecond
    """
    duration = timedelta(seconds=1_000_000_000)
    result = moment + duration
    return result