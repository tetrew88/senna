"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStorageEvents.timerUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerUnregistered
    target = TimerTarget()
    mothers = (TimerStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "timerStorageEvent",
        "event": "timer unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer unregistered event",
        "classDescription": "class contained all basic information/functinality of a timer unregistered event"
    }
