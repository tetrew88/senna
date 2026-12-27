"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.systemToolErrors.systemToolError import *
from classes.tools.systemTools.systemTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemToolError
    target = ToolTarget(SystemTool)
    mothers = (SystemToolEvent, ToolError)
    defaultValues = {
        "systemValue": "",
        "systemAction": "",
        "eventType": "systemToolError",
        "event": "system tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system tool error",
        "classDescription": "class contained all basic information/functinality of all system tool error of the core"
    }
