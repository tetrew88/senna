"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedLockTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockTool_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockTool

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockTool
    target = ToolTarget()
    mothers = (ToolStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "toolStateError",
        "event": "failed lock tool",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock tool error",
        "classDescription": "class contained all basic information/functinality of a failed lock tool error"
    }
