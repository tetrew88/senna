"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.placeToolEvents.placeToolEvent import *
from classes.tools.homeAutomationTools.placeTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceToolEvent
    target = ToolTarget(PlaceTool)