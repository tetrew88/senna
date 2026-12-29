"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_modRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModRemoved
    target = ModTarget()
    mothers = (ModOperationEvent,)
    defaultValues = {
        "modAction": "check",
        "eventType": "modOperationEvent",
        "event": "mod removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod removed event",
        "classDescription": "class contained all basic information/functinality of a mod removed event"
    }
