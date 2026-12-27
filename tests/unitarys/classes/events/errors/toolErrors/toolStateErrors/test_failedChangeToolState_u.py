"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedChangeToolState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeToolState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeToolState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeToolState
    target = ToolTarget()
    mothers = (ToolStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "toolStateError",
        "event": "failed change tool state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change tool state error",
        "classDescription": "class contained all basic information/functinality of a failed change tool state error"
    }
