"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageInactiveError
    target = SystemStockageTarget()
    mothers = (SystemComponentInactiveError, FolderInactiveError, SystemStockageStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemStockageStateError",
        "event": "system stockage inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of system stockage inactive error",
        "classDescription": "class contained all basic information/functinality of a system stockage inactive error"
    }
