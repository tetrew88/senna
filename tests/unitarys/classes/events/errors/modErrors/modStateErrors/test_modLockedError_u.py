"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.modLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModLockedError
    target = ModTarget()
    mothers = (ModStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "modStateError",
        "event": "mod locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of mod locked error",
        "classDescription": "class contained all basic information/functinality of a mod locked error"
    }
