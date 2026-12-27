"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemAccessEvents.operatingSystemInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemInspected
    target = OperatingSystemTarget()
    mothers = (SystemComponentInspected, OperatingSystemAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "operatingSystemAccessEvent",
        "event": "operating system inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system inspected event",
        "classDescription": "class contained all basic information/functinality of an operating system inspected event"
    }
