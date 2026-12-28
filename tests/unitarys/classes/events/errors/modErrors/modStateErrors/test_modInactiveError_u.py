"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.modInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModInactiveError
    target = ModTarget()
    mothers = (ModStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "modStateError",
        "event": "mod inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of mod inactive error",
        "classDescription": "class contained all basic information/functinality of a mod inactive error"
    }
