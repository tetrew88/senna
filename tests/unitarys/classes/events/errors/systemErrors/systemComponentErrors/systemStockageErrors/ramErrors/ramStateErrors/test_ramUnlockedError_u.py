"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamUnlockedError
    target = RamTarget()
    mothers = (SystemStockageUnlockedError, RamStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "ramStateError",
        "event": "ram unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of ram unlocked error",
        "classDescription": "class contained all basic information/functinality of a ram unlocked error"
    }
