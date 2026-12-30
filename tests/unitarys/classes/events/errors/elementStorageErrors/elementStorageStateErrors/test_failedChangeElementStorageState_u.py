"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.failedChangeElementStorageState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeElementStorageState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeElementStorageState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeElementStorageState
    target = ElementStorageTarget()
    mothers = (ElementStorageStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "elementStorageStateError",
        "event": "failed change element storage state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change element storage state error",
        "classDescription": "class contained all basic information/functinality of a failed change element storage state error"
    }