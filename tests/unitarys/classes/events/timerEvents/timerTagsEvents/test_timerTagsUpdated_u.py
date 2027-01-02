"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerTagsEvents.timerTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerTagsUpdated
    target = TimerTarget()
    mothers = (TimerTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "timerTagsEvent",
        "event": "timer tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer tags updated event",
        "classDescription": "class contained all basic information/functinality of a timer tags updated event"
    }
