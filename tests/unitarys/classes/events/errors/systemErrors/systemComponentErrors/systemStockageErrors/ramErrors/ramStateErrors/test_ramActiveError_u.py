"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamActiveError
    target = RamTarget()
    mothers = (SystemStockageActiveError, RamStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "ramStateError",
        "event": "ram active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of ram active error",
        "classDescription": "class contained all basic information/functinality of a ram active error"
    }
