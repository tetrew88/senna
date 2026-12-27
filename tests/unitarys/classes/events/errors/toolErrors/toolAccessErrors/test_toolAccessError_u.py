"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolAccessErrors.toolAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolAccessError
    target = ToolTarget()
    mothers = (ClassAccessError, ToolError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "toolAccessError",
        "event": "tool access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of tool access error",
        "classDescription": "class contained all basic information/functinality of all tool access error of the core"
    }
