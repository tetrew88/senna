"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.failedActivateElementStorage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateElementStorage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateElementStorage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateElementStorage
    target = ElementStorageTarget()
    mothers = (ElementStorageStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "elementStorageStateError",
        "event": "failed activate element storage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate element storage error",
        "classDescription": "class contained all basic information/functinality of a failed activate element storage error"
    }