"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerComparisonErrors.timerComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_timerComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the TimerComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = TimerComparisonError
    target = TimerTarget()
    mothers = (ClassComparisonError, TimerError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "timerComparisonError",
        "event": "timer comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of timer comparison error",
        "classDescription": "class contained all basic information/functinality of all timer comparison error of the core"
    }
