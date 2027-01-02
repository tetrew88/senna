"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerTagsEvents.timerTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerTagsEvent
    target = TimerTarget()
    mothers = (ClassTagsEvent, TimerEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "timerTagsEvent",
        "event": "timer tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer tags event",
        "classDescription": "class contained all basic information/functinality of a timer tags event"
    }
