"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedChangeSystemComponentPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeSystemComponentPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeSystemComponentPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeSystemComponentPriority
    target = SystemComponentTarget()
    mothers = (SystemComponentStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "systemComponentStateError",
        "event": "failed change system component priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change system component priority error",
        "classDescription": "class contained all basic information/functinality of a failed change system component priority error"
    }
