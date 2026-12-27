"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolError import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolError
    target = ToolTarget()
    mothers = (ToolEvent, ClassError)
    defaultValues = {
        "eventType": "toolError",
        "event": "tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool error",
        "classDescription": "class contained all basic information/functinality of all tool error of the core"
    }
