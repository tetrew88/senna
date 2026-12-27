"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedDisableTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableTool_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableTool

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableTool
    target = ToolTarget()
    mothers = (ToolStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "toolStateError",
        "event": "failed disable tool",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable tool error",
        "classDescription": "class contained all basic information/functinality of a failed disable tool error"
    }
