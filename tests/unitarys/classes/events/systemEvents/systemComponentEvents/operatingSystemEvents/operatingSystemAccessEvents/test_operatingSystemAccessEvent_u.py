"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemAccessEvents.operatingSystemAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemAccessEvent
    target = OperatingSystemTarget()
    mothers = (SystemComponentAccessEvent, OperatingSystemEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "operatingSystemAccessEvent",
        "event": "operating system access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system access event",
        "classDescription": "class contained all basic information/functinality of an operating system access event"
    }
