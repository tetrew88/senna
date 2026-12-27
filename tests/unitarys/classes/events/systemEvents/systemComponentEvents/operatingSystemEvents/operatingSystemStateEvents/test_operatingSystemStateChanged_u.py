"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemStateChanged
    target = OperatingSystemTarget()
    mothers = (SystemComponentStateChanged, OperatingSystemStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "operatingSystemStateEvent",
        "event": "operating system state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system state changed event",
        "classDescription": "class contained all basic information/functinality of an operating system state changed event"
    }
