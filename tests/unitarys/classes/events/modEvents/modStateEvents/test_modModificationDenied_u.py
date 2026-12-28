"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_modModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModModificationDenied
    target = ModTarget()
    mothers = (ModStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "modStateEvent",
        "event": "mod modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of mod modification denied event",
        "classDescription": "class contained all basic information/functinality of a mod modification denied event"
    }
