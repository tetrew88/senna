"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.passwordToolErrors.passwordToolError import *
from classes.tools.passwordTools.passwordTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_passwordToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PasswordToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PasswordToolError
    target = ToolTarget(PasswordTool)
    mothers = (PasswordToolEvent, ToolError)
    defaultValues = {
        "passwordAction": "",
        "eventType": "passwordToolError",
        "event": "password tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of password tool error",
        "classDescription": "class contained all basic information/functinality of all password tool error of the core"
    }
