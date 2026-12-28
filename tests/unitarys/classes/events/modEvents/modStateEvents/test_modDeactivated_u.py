"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modDeactivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_modDeactivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModDeactivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModDeactivated
    target = ModTarget()
    mothers = (ModStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "modStateEvent",
        "event": "mod deactivated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod deactivated event",
        "classDescription": "class contained all basic information/functinality of a mod deactivated event"
    }
