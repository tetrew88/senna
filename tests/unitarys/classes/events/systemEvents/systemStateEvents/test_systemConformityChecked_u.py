"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemConformityChecked
    target = SystemTarget()
    mothers = (SystemStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemStateEvent",
        "event": "system conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system conformity checked event",
        "classDescription": "class contained all basic information/functinality of a system conformity checked event"
    }
