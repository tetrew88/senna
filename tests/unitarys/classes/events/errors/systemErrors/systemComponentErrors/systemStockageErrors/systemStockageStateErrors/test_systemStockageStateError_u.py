"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageStateError
    target = SystemStockageTarget()
    mothers = (SystemComponentStateError, FolderStateError, SystemStockageError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "systemStockageStateError",
        "event": "system stockage state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage state error",
        "classDescription": "class contained all basic information/functinality of a system stockage state error"
    }
