"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageFullError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageFullError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageFullError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageFullError
    target = SystemStockageTarget()
    mothers = (SystemStockageStateError,)
    defaultValues = {
        "stateName": "stockageAvailableMemory",
        "oldState": "",
        "newState": "",
        "eventType": "systemStockageStateError",
        "event": "system stockage full error",
        "eventCode": 507,
        "eventLevel": 2,
        "description": "instance of system stockage full error",
        "classDescription": "class contained all basic information/functinality of a system stockage full error"
    }
