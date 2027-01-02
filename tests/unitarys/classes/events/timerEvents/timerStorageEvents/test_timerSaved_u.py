"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStorageEvents.timerSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerSaved
    target = TimerTarget()
    mothers = (TimerStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "timerStorageEvent",
        "event": "timer saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer saved event",
        "classDescription": "class contained all basic information/functinality of a timer saved event"
    }
