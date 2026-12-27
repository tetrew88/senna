"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageActiveError
    target = SystemStockageTarget()
    mothers = (SystemComponentActiveError, FolderActiveError, SystemStockageStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemStockageStateError",
        "event": "system stockage active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of system stockage active error",
        "classDescription": "class contained all basic information/functinality of a system stockage active error"
    }
