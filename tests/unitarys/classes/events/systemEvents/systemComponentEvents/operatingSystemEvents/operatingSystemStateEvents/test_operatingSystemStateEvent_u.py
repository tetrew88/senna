"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemStateEvent
    target = OperatingSystemTarget()
    mothers = (SystemComponentStateEvent, OperatingSystemEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "operatingSystemStateEvent",
        "event": "operating system state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system state event",
        "classDescription": "class contained all basic information/functinality of an operating system state event"
    }
