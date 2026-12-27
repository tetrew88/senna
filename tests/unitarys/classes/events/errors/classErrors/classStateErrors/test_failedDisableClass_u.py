"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedDisableClass import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableClass_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableClass

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableClass
    target = MainClassTarget()
    mothers = (ClassStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "classStateError",
        "event": "failed disable class",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable class error",
        "classDescription": "class contained all basic information/functinality of a failed disable class error"
    }
