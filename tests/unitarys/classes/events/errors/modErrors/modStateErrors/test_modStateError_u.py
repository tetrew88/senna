"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.modStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModStateError
    target = ModTarget()
    mothers = (ClassStateError, ModError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "modStateError",
        "event": "mod state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod state error",
        "classDescription": "class contained all basic information/functinality of all mod state error of the core"
    }
