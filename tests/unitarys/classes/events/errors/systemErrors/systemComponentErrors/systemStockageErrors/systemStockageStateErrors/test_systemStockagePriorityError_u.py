"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockagePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockagePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockagePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockagePriorityError
    target = SystemStockageTarget()
    mothers = (SystemComponentPriorityError, FolderPriorityError, SystemStockageStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "systemStockageStateError",
        "event": "system stockage priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of system stockage priority error",
        "classDescription": "class contained all basic information/functinality of a system stockage priority error"
    }
