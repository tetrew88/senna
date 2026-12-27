"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemConformityChecked
    target = OperatingSystemTarget()
    mothers = (SystemComponentConformityChecked, OperatingSystemStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "operatingSystemStateEvent",
        "event": "operating system conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system conformity checked event",
        "classDescription": "class contained all basic information/functinality of an operating system conformity checked event"
    }
