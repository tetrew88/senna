"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.failedChangeChildModePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeChildModePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeChildModePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeChildModePriority
    target = ChildModeTarget()
    mothers = (ChildModeStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "childModeStateError",
        "event": "failed change child mode priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change child mode priority error",
        "classDescription": "class contained all basic information/functinality of a failed change child mode priority error"
    }
