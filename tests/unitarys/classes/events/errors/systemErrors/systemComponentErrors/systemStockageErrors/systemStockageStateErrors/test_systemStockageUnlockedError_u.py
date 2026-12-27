"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageUnlockedError
    target = SystemStockageTarget()
    mothers = (SystemComponentUnlockedError, FolderUnlockedError, SystemStockageStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemStockageStateError",
        "event": "system stockage unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of system stockage unlocked error",
        "classDescription": "class contained all basic information/functinality of a system stockage unlocked error"
    }
