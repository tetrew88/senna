"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_modStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModStateEvent
    target = ModTarget()
    mothers = (ClassStateEvent, ModEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "modStateEvent",
        "event": "mod state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod state event",
        "classDescription": "class contained all basic information/functinality of a mod state event"
    }
