# 19 Datetime
# pip install pytz   (needed for the time zone part at the end)

import datetime
import pytz

# ---------------------------------------------------------------
# NAIVE vs AWARE
# naive = no time zone info (simple, what most people use)
# aware = has time zone info (only needed for detailed time zone work)
# We start with naive.
# ---------------------------------------------------------------

# ---------- 1. date: year, month, day ----------
d = datetime.date(2016, 7, 24)
print(d)                         # 2016-07-24
# NO leading zeros: 7, not 07 (07 is a SyntaxError)

tday = datetime.date.today()     # current local date
print(tday)

print(tday.year)
print(tday.month)
print(tday.day)

# Day of the week
print(tday.weekday())            # Monday = 0 ... Sunday = 6
print(tday.isoweekday())         # Monday = 1 ... Sunday = 7

# ---------- 2. timedelta: a duration (days, seconds, ...) ----------
tdelta = datetime.timedelta(days=7)

print(tday + tdelta)             # date 7 days from today
print(tday - tdelta)             # date 1 week ago

# date + timedelta -> date
# date - date      -> timedelta  (difference between two dates)

# Days until my birthday (replace with your own upcoming date)
birthday = datetime.date(2027, 3, 15)
till_bday = birthday - tday
print(till_bday.days)            # days left (use .days, not months)
print(till_bday.total_seconds()) # same gap in seconds

# ---------- 3. time: hour, minute, second, microsecond ----------
t = datetime.time(9, 30, 45, 100000)
print(t)                         # 09:30:45.100000
print(t.hour)
print(t.minute)
print(t.second)
print(t.microsecond)

# ---------- 4. datetime: date + time together ----------
# Order: year, month, day, hour, minute, second, microsecond
dt = datetime.datetime(2016, 7, 26, 12, 30, 45, 100000)
print(dt)
print(dt.date())
print(dt.time())
print(dt.year)
print(dt.month)

# ---------- 5. today / now / utcnow ----------
dt_today = datetime.datetime.today()   # local date+time, tzinfo = None
dt_now = datetime.datetime.now()       # local date+time, tzinfo = None
                                       # (now(tz=...) accepts a time zone object)
dt_utcnow = datetime.datetime.utcnow() # UTC time, but tzinfo is STILL None
                                       # (deprecated since Python 3.12,
                                       #  use datetime.now(tz=pytz.UTC))
print(dt_today)
print(dt_now)
print(dt_utcnow)
# None of these are time zone aware. We have to set the zone ourselves.

# ---------------------------------------------------------------
# AWARE datetimes with pytz
# (Python docs recommend pytz; newer docs prefer the built-in zoneinfo, 3.9+)
# ---------------------------------------------------------------

# Aware datetime by passing tzinfo (no microseconds given, so none shown)
dt = datetime.datetime(2016, 7, 27, 12, 30, 45, tzinfo=pytz.UTC)
print(dt)                        # 2016-07-27 12:30:45+00:00

# Aware "now" (microseconds included)
dt_now = datetime.datetime.now(tz=pytz.UTC)
print(dt_now)

# Make utcnow() aware by stamping UTC on it
dt_utcnow = datetime.datetime.utcnow().replace(tzinfo=pytz.UTC)

# Convert to another time zone
dt_mtn = dt_utcnow.astimezone(pytz.timezone('US/Mountain'))
print(dt_mtn)                    # current time in that location

# All time zone names available in pytz
# for tz in pytz.all_timezones:
#     print(tz)
# ('US/Mountain' is a legacy name; 'America/Denver' is the modern one)

# ---------- Naive -> aware ----------
# astimezone() on a naive datetime: error in old Python (<3.6), and in
# current Python it silently assumes system local time.
# Safer habit: localize first, then convert.
dt_naive = datetime.datetime.now()                 # naive local time
mountain_tz = pytz.timezone('US/Mountain')
dt_mtn = mountain_tz.localize(dt_naive)            # now aware (Mountain)
dt_east = dt_mtn.astimezone(pytz.timezone('US/Eastern'))
print(dt_east)                   # shows date, time and tz offset

# ---------------------------------------------------------------
# Formatting: datetime <-> string
# ---------------------------------------------------------------
print(dt_mtn.isoformat())        # ISO international format

# strftime: datetime -> string   (f = format)
dt_str = dt_mtn.strftime('%B %d, %Y')
print(dt_str)                    # e.g. July 26, 2016
# a string only supports string operations, not datetime operations

# strptime: string -> datetime   (p = parse)
# format codes must match the string exactly
dt2 = datetime.datetime.strptime(dt_str, '%B %d, %Y')
print(dt2)

# Common format codes
# %B  full month name   July
# %b  short month name  Jul
# %d  day of month      26
# %Y  4-digit year      2016
# %y  2-digit year      16
# %H  hour (24h)        12
# %M  minute            30
# %S  second            45
# Full list: Python docs -> datetime -> strftime() and strptime() behavior
