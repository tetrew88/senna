"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedUnlockSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockSystem
    target = SystemTarget()
    mothers = (SystemStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemStateError",
        "event": "failed unlock system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock system error",
        "classDescription": "class contained all basic information/functinality of a failed unlock system error"
    }
