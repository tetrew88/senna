"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedLockSystemComponent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockSystemComponent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockSystemComponent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockSystemComponent
    target = SystemComponentTarget()
    mothers = (SystemComponentStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemComponentStateError",
        "event": "failed lock system component",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock system component error",
        "classDescription": "class contained all basic information/functinality of a failed lock system component error"
    }
