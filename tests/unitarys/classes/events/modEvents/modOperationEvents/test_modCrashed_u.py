"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modCrashed import *
from tests.commons.commonTargetEventTests_u import *

class Test_modCrashed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModCrashed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModCrashed
    target = ModTarget()
    mothers = (ModOperationEvent,)
    defaultValues = {
        "modErrorName": "",
        "modAction": "",
        "eventType": "modOperationEvent",
        "event": "mod crashed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod crashed event",
        "classDescription": "class contained all basic information/functinality of a mod crashed event"
    }
