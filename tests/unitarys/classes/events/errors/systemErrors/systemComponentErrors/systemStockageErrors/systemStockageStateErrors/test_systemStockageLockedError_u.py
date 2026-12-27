"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageLockedError
    target = SystemStockageTarget()
    mothers = (SystemComponentLockedError, FolderLockedError, SystemStockageStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemStockageStateError",
        "event": "system stockage locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of system stockage locked error",
        "classDescription": "class contained all basic information/functinality of a system stockage locked error"
    }
