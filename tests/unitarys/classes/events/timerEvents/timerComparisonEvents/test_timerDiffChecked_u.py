"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerComparisonEvents.timerDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_timerDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the TimerDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = TimerDiffChecked
    target = TimerTarget()
    mothers = (TimerComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "timerComparisonEvent",
        "event": "timer diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer diff checked event",
        "classDescription": "class contained all basic information/functinality of a timer diff checked event"
    }
