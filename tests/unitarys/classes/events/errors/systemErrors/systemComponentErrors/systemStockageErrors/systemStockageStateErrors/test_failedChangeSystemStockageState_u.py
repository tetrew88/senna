"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedChangeSystemStockageState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeSystemStockageState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeSystemStockageState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeSystemStockageState
    target = SystemStockageTarget()
    mothers = (FailedChangeSystemComponentState, FailedChangeFolderState, SystemStockageStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "systemStockageStateError",
        "event": "failed change system stockage state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change system stockage state error",
        "classDescription": "class contained all basic information/functinality of a failed change system stockage state error"
    }
