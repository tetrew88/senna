"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modAccessEvents.modInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_modInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModInspected
    target = ModTarget()
    mothers = (ModAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "modAccessEvent",
        "event": "mod inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod inspected event",
        "classDescription": "class contained all basic information/functinality of a mod inspected event"
    }
