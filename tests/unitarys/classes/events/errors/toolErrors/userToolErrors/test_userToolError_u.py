"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.userToolErrors.userToolError import *
from classes.tools.userTools.userTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_userToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserToolError
    target = ToolTarget(UserTool)
    mothers = (UserToolEvent, ToolError)
    defaultValues = {
        "userAction": "",
        "eventType": "userToolError",
        "event": "user tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user tool error",
        "classDescription": "class contained all basic information/functinality of all user tool error of the core"
    }
