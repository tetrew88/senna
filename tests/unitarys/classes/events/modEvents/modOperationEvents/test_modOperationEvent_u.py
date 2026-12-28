"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_modOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModOperationEvent
    target = ModTarget()
    mothers = (ModEvent,)
    defaultValues = {
        "modAction": "",
        "eventType": "modOperationEvent",
        "event": "mod operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod operation event",
        "classDescription": "class contained all basic information/functinality of all mod operation event of the core"
    }
