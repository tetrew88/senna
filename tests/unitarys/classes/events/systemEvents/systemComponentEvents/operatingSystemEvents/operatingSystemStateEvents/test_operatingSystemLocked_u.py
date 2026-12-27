"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemLocked
    target = OperatingSystemTarget()
    mothers = (SystemComponentLocked, OperatingSystemStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "operatingSystemStateEvent",
        "event": "operating system locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system locked event",
        "classDescription": "class contained all basic information/functinality of an operating system locked event"
    }
