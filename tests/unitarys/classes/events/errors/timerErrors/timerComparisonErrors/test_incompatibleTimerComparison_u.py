"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerComparisonErrors.incompatibleTimerComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleTimerComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleTimerComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleTimerComparison
    target = TimerTarget()
    mothers = (TimerComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "timerComparisonError",
        "event": "incompatible timer comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible timer comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible timer comparison error"
    }
