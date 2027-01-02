"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerComparisonErrors.failedCheckTimerEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckTimerEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckTimerEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckTimerEquality
    target = TimerTarget()
    mothers = (TimerComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "timerComparisonError",
        "event": "failed check timer equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check timer equality error",
        "classDescription": "class contained all basic information/functinality of a failed check timer equality error"
    }
