"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_modEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModEvent
    target = ModTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "modEvent",
        "event": "mod event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod event",
        "classDescription": "class contained all basic information/functinality of all mod event of the core"
    }
