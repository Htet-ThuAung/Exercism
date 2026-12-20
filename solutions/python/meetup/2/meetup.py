import calendar
from datetime import date

# subclassing the built-in ValueError to create MeetupDayException
class MeetupDayException(ValueError):
    """Exception raised when the Meetup weekday and count do not result in a valid date.

    message: explanation of the error.

    """
    def __init__(self):
        super().__init__("That day does not exist.")


def meetup(year, month, week, day_of_week):
    """
    Arguments:
        year: year of the meetup
        month: month of the meetup
        week: week descriptor
        day_of_week: day of the week

    Returns:
        the actual calendar date
        """
    
    week_indexes = {
        "first": 0,
        "second": 1,
        "third": 2,
        "fourth":3,
        "fifth":4,
        "last": -1,
    }

    cal = calendar.monthcalendar(year, month)
    days = list(calendar.day_name)

    day_index = days.index(day_of_week)

    weekdays = []

    selected_day = None
    for row in cal:
        if row[day_index] != 0:
            weekdays.append(row[day_index])


    if week == "teenth":
        for day in weekdays:
            if 13 <= day <= 19:
                selected_day = day
    else:
        try:
            selected_day = weekdays[week_indexes[week]]
        except IndexError as e:
            raise MeetupDayException() from e


    return date(year, month, selected_day)