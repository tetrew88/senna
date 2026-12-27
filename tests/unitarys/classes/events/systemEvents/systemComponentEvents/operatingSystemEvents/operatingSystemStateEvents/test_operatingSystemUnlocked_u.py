"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemUnlocked
    target = OperatingSystemTarget()
    mothers = (SystemComponentUnlocked, OperatingSystemStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "operatingSystemStateEvent",
        "event": "operating system unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system unlocked event",
        "classDescription": "class contained all basic information/functinality of an operating system unlocked event"
    }
