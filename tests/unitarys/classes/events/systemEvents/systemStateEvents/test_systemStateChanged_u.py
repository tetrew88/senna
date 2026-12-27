"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStateChanged
    target = SystemTarget()
    mothers = (SystemStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "systemStateEvent",
        "event": "system state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system state changed event",
        "classDescription": "class contained all basic information/functinality of a system state changed event"
    }
