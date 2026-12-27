"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramFullError import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramFullError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamFullError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamFullError
    target = RamTarget()
    mothers = (SystemStockageFullError, RamStateError)
    defaultValues = {
        "stateName": "stockageAvailableMemory",
        "oldState": "",
        "newState": "",
        "eventType": "ramStateError",
        "event": "ram full error",
        "eventCode": 507,
        "eventLevel": 2,
        "description": "instance of ram full error",
        "classDescription": "class contained all basic information/functinality of a ram full error"
    }
