"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerComparisonEvents.timerEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_timerEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the TimerEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = TimerEqualityChecked
    target = TimerTarget()
    mothers = (TimerComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "timerComparisonEvent",
        "event": "timer equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer equality checked event",
        "classDescription": "class contained all basic information/functinality of a timer equality checked event"
    }
