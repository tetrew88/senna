"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStorageEvents.timerStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerStorageEvent
    target = TimerTarget()
    mothers = (ClassStorageEvent, TimerEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "timerStorageEvent",
        "event": "timer storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer storage event",
        "classDescription": "class contained all basic information/functinality of a timer storage event"
    }
