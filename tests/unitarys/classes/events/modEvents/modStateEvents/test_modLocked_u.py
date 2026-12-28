"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_modLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModLocked
    target = ModTarget()
    mothers = (ModStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "modStateEvent",
        "event": "mod locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod locked event",
        "classDescription": "class contained all basic information/functinality of a mod locked event"
    }
