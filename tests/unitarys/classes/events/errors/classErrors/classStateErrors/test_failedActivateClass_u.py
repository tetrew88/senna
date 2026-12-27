"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedActivateClass import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateClass_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateClass

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateClass
    target = MainClassTarget()
    mothers = (ClassStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "classStateError",
        "event": "failed activate class",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate class error",
        "classDescription": "class contained all basic information/functinality of a failed activate class error"
    }
