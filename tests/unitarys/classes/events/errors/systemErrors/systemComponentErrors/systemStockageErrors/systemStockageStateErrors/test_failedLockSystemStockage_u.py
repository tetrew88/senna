"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedLockSystemStockage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockSystemStockage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockSystemStockage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockSystemStockage
    target = SystemStockageTarget()
    mothers = (FailedLockSystemComponent, FailedLockFolder, SystemStockageStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemStockageStateError",
        "event": "failed lock system stockage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock system stockage error",
        "classDescription": "class contained all basic information/functinality of a failed lock system stockage error"
    }
