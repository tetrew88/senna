"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.modUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModUnlockedError
    target = ModTarget()
    mothers = (ModStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "modStateError",
        "event": "mod unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of mod unlocked error",
        "classDescription": "class contained all basic information/functinality of a mod unlocked error"
    }
