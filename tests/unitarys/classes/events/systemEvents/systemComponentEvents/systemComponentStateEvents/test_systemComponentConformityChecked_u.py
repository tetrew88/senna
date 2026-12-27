"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentConformityChecked
    target = SystemComponentTarget()
    mothers = (SystemComponentStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemComponentStateEvent",
        "event": "system component conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component conformity checked event",
        "classDescription": "class contained all basic information/functinality of a system component conformity checked event"
    }
