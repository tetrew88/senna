"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.failedDisableElementStorage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableElementStorage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableElementStorage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableElementStorage
    target = ElementStorageTarget()
    mothers = (ElementStorageStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "elementStorageStateError",
        "event": "failed disable element storage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable element storage error",
        "classDescription": "class contained all basic information/functinality of a failed disable element storage error"
    }