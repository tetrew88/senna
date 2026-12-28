"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.modToolErrors.modToolError import *
from classes.tools.modTools.modTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_modToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModToolError
    target = ToolTarget(ModTool)
    mothers = (ModToolEvent, ToolError)
    defaultValues = {
        "modName": "",
        "modAction": "",
        "eventType": "modToolError",
        "event": "mod tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod tool error",
        "classDescription": "class contained all basic information/functinality of all mod tool error of the core"
    }
