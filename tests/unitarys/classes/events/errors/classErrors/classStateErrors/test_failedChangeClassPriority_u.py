"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedChangeClassPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeClassPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeClassPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeClassPriority
    target = MainClassTarget()
    mothers = (ClassStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "classStateError",
        "event": "failed change class priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change class priority error",
        "classDescription": "class contained all basic information/functinality of a failed change class priority error"
    }
