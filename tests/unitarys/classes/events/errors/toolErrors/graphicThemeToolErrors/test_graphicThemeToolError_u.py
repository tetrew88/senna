"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.graphicThemeToolErrors.graphicThemeToolError import *
from classes.tools.graphicThemeTools.graphicThemeTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeToolError
    target = ToolTarget(GraphicThemeTool)
    mothers = (GraphicThemeToolEvent, ToolError)
    defaultValues = {
        "graphicThemeValue": "",
        "graphicThemeOperation": "",
        "eventType": "graphicThemeToolError",
        "event": "graphic theme tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme tool error",
        "classDescription": "class contained all basic information/functinality of all graphic theme tool error of the core"
    }
