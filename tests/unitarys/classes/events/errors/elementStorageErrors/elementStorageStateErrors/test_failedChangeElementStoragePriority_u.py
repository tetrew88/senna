"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.failedChangeElementStoragePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeElementStoragePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeElementStoragePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeElementStoragePriority
    target = ElementStorageTarget()
    mothers = (ElementStorageStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "elementStorageStateError",
        "event": "failed change element storage priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change element storage priority error",
        "classDescription": "class contained all basic information/functinality of a failed change element storage priority error"
    }