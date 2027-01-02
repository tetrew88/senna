"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerTagsEvents.timerTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerTagRemoved
    target = TimerTarget()
    mothers = (TimerTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "timerTagsEvent",
        "event": "timer tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer tag removed event",
        "classDescription": "class contained all basic information/functinality of a timer tag removed event"
    }
