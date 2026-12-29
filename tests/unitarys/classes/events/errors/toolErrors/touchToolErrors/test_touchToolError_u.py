"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.touchToolErrors.touchToolError import *
from classes.tools.touchTools.touchTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_touchToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TouchToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TouchToolError
    target = ToolTarget(TouchTool)
    mothers = (TouchToolEvent, ToolError)
    defaultValues = {
        "graphicElementName": "",
        "touchGesture": "",
        "eventType": "touchToolError",
        "event": "touch tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of touch tool error",
        "classDescription": "class contained all basic information/functinality of all touch tool error of the core"
    }
