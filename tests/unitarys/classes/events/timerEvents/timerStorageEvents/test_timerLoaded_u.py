"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStorageEvents.timerLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerLoaded
    target = TimerTarget()
    mothers = (TimerStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "timerStorageEvent",
        "event": "timer loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer loaded event",
        "classDescription": "class contained all basic information/functinality of a timer loaded event"
    }
