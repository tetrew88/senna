"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemLifeCycleEvent
    target = OperatingSystemTarget()
    mothers = (SystemComponentLifeCycleEvent, OperatingSystemEvent)
    defaultValues = {
        "eventType": "operatingSystemLifeCycleEvent",
        "event": "operating system life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system life cycle event",
        "classDescription": "class contained all basic information/functinality of an operating system life cycle event"
    }
