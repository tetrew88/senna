"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamInactiveError
    target = RamTarget()
    mothers = (SystemStockageInactiveError, RamStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "ramStateError",
        "event": "ram inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of ram inactive error",
        "classDescription": "class contained all basic information/functinality of a ram inactive error"
    }
