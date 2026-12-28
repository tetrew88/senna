"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.modActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModActiveError
    target = ModTarget()
    mothers = (ModStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "modStateError",
        "event": "mod active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of mod active error",
        "classDescription": "class contained all basic information/functinality of a mod active error"
    }
