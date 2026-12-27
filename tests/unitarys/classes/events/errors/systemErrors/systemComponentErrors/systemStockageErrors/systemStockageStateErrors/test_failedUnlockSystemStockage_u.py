"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedUnlockSystemStockage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockSystemStockage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockSystemStockage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockSystemStockage
    target = SystemStockageTarget()
    mothers = (FailedUnlockSystemComponent, FailedUnlockFolder, SystemStockageStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemStockageStateError",
        "event": "failed unlock system stockage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock system stockage error",
        "classDescription": "class contained all basic information/functinality of a failed unlock system stockage error"
    }
