"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_modPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModPriorityChanged
    target = ModTarget()
    mothers = (ModStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "modStateEvent",
        "event": "mod priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod priority changed event",
        "classDescription": "class contained all basic information/functinality of a mod priority changed event"
    }
