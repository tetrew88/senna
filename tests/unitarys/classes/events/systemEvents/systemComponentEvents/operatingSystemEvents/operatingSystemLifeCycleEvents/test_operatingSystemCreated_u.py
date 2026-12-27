"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemCreated
    target = OperatingSystemTarget()
    mothers = (SystemComponentCreated, OperatingSystemLifeCycleEvent)
    defaultValues = {
        "eventType": "operatingSystemLifeCycleEvent",
        "event": "operating system created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system created event",
        "classDescription": "class contained all basic information/functinality of an operating system created event"
    }
