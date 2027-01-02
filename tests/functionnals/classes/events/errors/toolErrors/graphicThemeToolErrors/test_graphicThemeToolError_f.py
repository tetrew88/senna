"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.graphicThemeToolErrors.graphicThemeToolError import *
from classes.tools.graphicThemeTools.graphicThemeTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeToolError
    target = ToolTarget(GraphicThemeTool)
