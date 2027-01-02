"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerComparisonEvents.timerComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_timerComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the TimerComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = TimerComparisonEvent
    target = TimerTarget()
    mothers = (ClassComparisonEvent, TimerEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "timerComparisonEvent",
        "event": "timer comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer comparison event",
        "classDescription": "class contained all basic information/functinality of a timer comparison event"
    }
