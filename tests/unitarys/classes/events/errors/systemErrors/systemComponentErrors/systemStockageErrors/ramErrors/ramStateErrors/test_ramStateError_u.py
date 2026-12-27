"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamStateError
    target = RamTarget()
    mothers = (SystemStockageStateError, RamError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "ramStateError",
        "event": "ram state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram state error",
        "classDescription": "class contained all basic information/functinality of a ram state error"
    }
