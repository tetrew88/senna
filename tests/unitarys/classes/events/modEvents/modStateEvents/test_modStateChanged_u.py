"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_modStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModStateChanged
    target = ModTarget()
    mothers = (ModStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "modStateEvent",
        "event": "mod state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod state changed event",
        "classDescription": "class contained all basic information/functinality of a mod state changed event"
    }
