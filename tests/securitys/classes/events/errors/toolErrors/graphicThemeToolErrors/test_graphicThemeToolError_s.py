"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.graphicThemeToolErrors.graphicThemeToolError import *
from classes.tools.graphicThemeTools.graphicThemeTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeToolError
    target = ToolTarget(GraphicThemeTool)
