"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedChangeSystemPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeSystemPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeSystemPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeSystemPriority
    target = SystemTarget()
    mothers = (SystemStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "systemStateError",
        "event": "failed change system priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change system priority error",
        "classDescription": "class contained all basic information/functinality of a failed change system priority error"
    }
