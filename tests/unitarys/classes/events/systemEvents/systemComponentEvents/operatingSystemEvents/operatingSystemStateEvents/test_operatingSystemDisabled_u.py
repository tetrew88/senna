"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemDisabled
    target = OperatingSystemTarget()
    mothers = (SystemComponentDisabled, OperatingSystemStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "operatingSystemStateEvent",
        "event": "operating system disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system disabled event",
        "classDescription": "class contained all basic information/functinality of an operating system disabled event"
    }
