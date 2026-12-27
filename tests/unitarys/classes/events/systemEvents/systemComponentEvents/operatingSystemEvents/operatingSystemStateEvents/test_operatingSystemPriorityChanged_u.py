"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemPriorityChanged
    target = OperatingSystemTarget()
    mothers = (SystemComponentPriorityChanged, OperatingSystemStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "operatingSystemStateEvent",
        "event": "operating system priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system priority changed event",
        "classDescription": "class contained all basic information/functinality of an operating system priority changed event"
    }
