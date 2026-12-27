"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedActivateTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateTool_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateTool

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateTool
    target = ToolTarget()
    mothers = (ToolStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "toolStateError",
        "event": "failed activate tool",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate tool error",
        "classDescription": "class contained all basic information/functinality of a failed activate tool error"
    }
