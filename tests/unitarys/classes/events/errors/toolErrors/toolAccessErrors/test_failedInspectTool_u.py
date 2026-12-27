"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolAccessErrors.failedInspectTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectTool_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectTool

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectTool
    target = ToolTarget()
    mothers = (ToolAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "toolAccessError",
        "event": "failed inspect tool",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect tool error",
        "classDescription": "class contained all basic information/functinality of a failed inspect tool error"
    }
