"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStorageEvents.timerRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerRegistered
    target = TimerTarget()
    mothers = (TimerStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "timerStorageEvent",
        "event": "timer registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer registered event",
        "classDescription": "class contained all basic information/functinality of a timer registered event"
    }
