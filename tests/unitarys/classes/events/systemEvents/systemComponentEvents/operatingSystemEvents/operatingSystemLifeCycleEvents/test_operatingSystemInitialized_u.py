"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemInitialized
    target = OperatingSystemTarget()
    mothers = (SystemComponentInitialized, OperatingSystemLifeCycleEvent)
    defaultValues = {
        "eventType": "operatingSystemLifeCycleEvent",
        "event": "operating system initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system initialized event",
        "classDescription": "class contained all basic information/functinality of an operating system initialized event"
    }
