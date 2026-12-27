"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemUnlockedError
    target = SystemTarget()
    mothers = (SystemStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemStateError",
        "event": "system unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of system unlocked error",
        "classDescription": "class contained all basic information/functinality of a system unlocked error"
    }
