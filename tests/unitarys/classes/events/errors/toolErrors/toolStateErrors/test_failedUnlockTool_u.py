"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedUnlockTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockTool_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockTool

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockTool
    target = ToolTarget()
    mothers = (ToolStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "toolStateError",
        "event": "failed unlock tool",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock tool error",
        "classDescription": "class contained all basic information/functinality of a failed unlock tool error"
    }
