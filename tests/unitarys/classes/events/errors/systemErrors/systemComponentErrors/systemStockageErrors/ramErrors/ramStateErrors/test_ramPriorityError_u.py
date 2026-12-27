"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamPriorityError
    target = RamTarget()
    mothers = (SystemStockagePriorityError, RamStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "ramStateError",
        "event": "ram priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of ram priority error",
        "classDescription": "class contained all basic information/functinality of a ram priority error"
    }
