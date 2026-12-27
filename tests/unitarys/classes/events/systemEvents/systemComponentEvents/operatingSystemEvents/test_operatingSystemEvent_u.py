"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemEvent
    target = OperatingSystemTarget()
    mothers = (SystemComponentEvent,)
    defaultValues = {
        "eventType": "operatingSystemEvent",
        "event": "operating system event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system event",
        "classDescription": "class contained all basic information/functinality of all operating system event of the core"
    }
