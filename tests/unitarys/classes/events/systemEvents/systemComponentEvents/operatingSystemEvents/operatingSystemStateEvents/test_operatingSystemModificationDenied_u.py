"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemModificationDenied
    target = OperatingSystemTarget()
    mothers = (SystemComponentModificationDenied, OperatingSystemStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "operatingSystemStateEvent",
        "event": "operating system modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of operating system modification denied event",
        "classDescription": "class contained all basic information/functinality of an operating system modification denied event"
    }
