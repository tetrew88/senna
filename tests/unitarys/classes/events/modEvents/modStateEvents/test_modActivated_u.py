"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_modActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModActivated
    target = ModTarget()
    mothers = (ModStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "modStateEvent",
        "event": "mod activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod activated event",
        "classDescription": "class contained all basic information/functinality of a mod activated event"
    }
