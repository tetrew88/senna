"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.modPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModPriorityError
    target = ModTarget()
    mothers = (ModStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "modStateError",
        "event": "mod priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of mod priority error",
        "classDescription": "class contained all basic information/functinality of a mod priority error"
    }
