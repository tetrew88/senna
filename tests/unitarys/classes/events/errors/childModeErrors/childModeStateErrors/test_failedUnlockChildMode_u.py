"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.failedUnlockChildMode import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockChildMode_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockChildMode

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockChildMode
    target = ChildModeTarget()
    mothers = (ChildModeStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "childModeStateError",
        "event": "failed unlock child mode",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock child mode error",
        "classDescription": "class contained all basic information/functinality of a failed unlock child mode error"
    }
