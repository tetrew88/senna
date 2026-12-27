"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemExpired
    target = OperatingSystemTarget()
    mothers = (SystemComponentExpired, OperatingSystemLifeCycleEvent)
    defaultValues = {
        "eventType": "operatingSystemLifeCycleEvent",
        "event": "operating system expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system expired event",
        "classDescription": "class contained all basic information/functinality of an operating system expired event"
    }
