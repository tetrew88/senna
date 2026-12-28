"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modEnabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_modEnabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModEnabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModEnabled
    target = ModTarget()
    mothers = (ModOperationEvent,)
    defaultValues = {
        "modAction": "enable",
        "eventType": "modOperationEvent",
        "event": "mod enabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod enabled event",
        "classDescription": "class contained all basic information/functinality of a mod enabled event"
    }
