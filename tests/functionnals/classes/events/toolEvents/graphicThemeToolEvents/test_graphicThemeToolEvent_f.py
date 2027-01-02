"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.graphicThemeToolEvents.graphicThemeToolEvent import *
from classes.tools.graphicThemeTools.graphicThemeTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeToolEvent
    target = ToolTarget(GraphicThemeTool)
