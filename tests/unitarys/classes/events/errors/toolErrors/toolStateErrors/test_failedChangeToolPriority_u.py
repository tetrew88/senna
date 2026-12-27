"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedChangeToolPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeToolPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeToolPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeToolPriority
    target = ToolTarget()
    mothers = (ToolStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "toolStateError",
        "event": "failed change tool priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change tool priority error",
        "classDescription": "class contained all basic information/functinality of a failed change tool priority error"
    }
