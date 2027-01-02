"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.graphicThemeToolEvents.graphicThemeToolEvent import *
from classes.tools.graphicThemeTools.graphicThemeTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeToolEvent
    target = ToolTarget(GraphicThemeTool)
