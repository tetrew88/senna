"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerTagsEvents.timerTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerTagAdded
    target = TimerTarget()
    mothers = (TimerTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "timerTagsEvent",
        "event": "timer tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer tag added event",
        "classDescription": "class contained all basic information/functinality of a timer tag added event"
    }
