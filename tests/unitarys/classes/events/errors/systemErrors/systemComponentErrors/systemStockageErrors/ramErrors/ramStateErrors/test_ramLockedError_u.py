"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamLockedError
    target = RamTarget()
    mothers = (SystemStockageLockedError, RamStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "ramStateError",
        "event": "ram locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of ram locked error",
        "classDescription": "class contained all basic information/functinality of a ram locked error"
    }
