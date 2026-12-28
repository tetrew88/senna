"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_modConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModConformityChecked
    target = ModTarget()
    mothers = (ModStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "modStateEvent",
        "event": "mod conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod conformity checked event",
        "classDescription": "class contained all basic information/functinality of a mod conformity checked event"
    }
