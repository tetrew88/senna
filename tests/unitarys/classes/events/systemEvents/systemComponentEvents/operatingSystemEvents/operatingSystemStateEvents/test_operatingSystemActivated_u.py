"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemActivated
    target = OperatingSystemTarget()
    mothers = (SystemComponentActivated, OperatingSystemStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "operatingSystemStateEvent",
        "event": "operating system activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system activated event",
        "classDescription": "class contained all basic information/functinality of an operating system activated event"
    }
