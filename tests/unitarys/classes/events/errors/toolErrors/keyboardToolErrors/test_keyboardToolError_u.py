"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.keyboardToolErrors.keyboardToolError import *
from classes.tools.keyboardTools.keyboardTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_keyboardToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the KeyboardToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = KeyboardToolError
    target = ToolTarget(KeyboardTool)
    mothers = (KeyboardToolEvent, ToolError)
    defaultValues = {
        "keyboardValue": "",
        "keyboardOperation": "",
        "eventType": "keyboardToolError",
        "event": "keyboard tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of keyboard tool error",
        "classDescription": "class contained all basic information/functinality of all keyboard tool error of the core"
    }
