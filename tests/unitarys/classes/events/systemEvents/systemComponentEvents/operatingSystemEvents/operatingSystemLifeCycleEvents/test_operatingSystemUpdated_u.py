"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemUpdated
    target = OperatingSystemTarget()
    mothers = (SystemComponentUpdated, OperatingSystemLifeCycleEvent)
    defaultValues = {
        "eventType": "operatingSystemLifeCycleEvent",
        "event": "operating system updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system updated event",
        "classDescription": "class contained all basic information/functinality of an operating system updated event"
    }
