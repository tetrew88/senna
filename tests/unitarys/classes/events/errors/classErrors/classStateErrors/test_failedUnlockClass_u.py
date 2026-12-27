"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedUnlockClass import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockClass_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockClass

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockClass
    target = MainClassTarget()
    mothers = (ClassStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "classStateError",
        "event": "failed unlock class",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock class error",
        "classDescription": "class contained all basic information/functinality of a failed unlock class error"
    }
