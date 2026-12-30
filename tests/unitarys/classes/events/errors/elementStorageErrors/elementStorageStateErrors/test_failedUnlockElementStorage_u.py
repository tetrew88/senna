"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.failedUnlockElementStorage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockElementStorage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockElementStorage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockElementStorage
    target = ElementStorageTarget()
    mothers = (ElementStorageStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "elementStorageStateError",
        "event": "failed unlock element storage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock element storage error",
        "classDescription": "class contained all basic information/functinality of a failed unlock element storage error"
    }