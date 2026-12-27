"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedLockClass import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockClass_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockClass

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockClass
    target = MainClassTarget()
    mothers = (ClassStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "classStateError",
        "event": "failed lock class",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock class error",
        "classDescription": "class contained all basic information/functinality of a failed lock class error"
    }
