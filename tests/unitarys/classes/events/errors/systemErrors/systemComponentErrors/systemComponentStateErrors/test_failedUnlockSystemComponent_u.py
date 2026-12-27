"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedUnlockSystemComponent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockSystemComponent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockSystemComponent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockSystemComponent
    target = SystemComponentTarget()
    mothers = (SystemComponentStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemComponentStateError",
        "event": "failed unlock system component",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock system component error",
        "classDescription": "class contained all basic information/functinality of a failed unlock system component error"
    }
