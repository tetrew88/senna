"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.failedLockElementStorage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockElementStorage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockElementStorage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockElementStorage
    target = ElementStorageTarget()
    mothers = (ElementStorageStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "elementStorageStateError",
        "event": "failed lock element storage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock element storage error",
        "classDescription": "class contained all basic information/functinality of a failed lock element storage error"
    }