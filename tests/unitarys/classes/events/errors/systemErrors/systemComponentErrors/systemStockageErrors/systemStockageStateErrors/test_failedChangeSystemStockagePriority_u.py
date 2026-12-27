"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedChangeSystemStockagePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeSystemStockagePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeSystemStockagePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeSystemStockagePriority
    target = SystemStockageTarget()
    mothers = (FailedChangeSystemComponentPriority, FailedChangeFolderPriority, SystemStockageStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "systemStockageStateError",
        "event": "failed change system stockage priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change system stockage priority error",
        "classDescription": "class contained all basic information/functinality of a failed change system stockage priority error"
    }
