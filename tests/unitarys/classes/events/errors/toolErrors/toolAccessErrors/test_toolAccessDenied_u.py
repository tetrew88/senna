"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolAccessErrors.toolAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolAccessDenied
    target = ToolTarget()
    mothers = (ToolAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "toolAccessError",
        "event": "tool access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of tool access denied error",
        "classDescription": "class contained all basic information/functinality of a tool access denied error"
    }
