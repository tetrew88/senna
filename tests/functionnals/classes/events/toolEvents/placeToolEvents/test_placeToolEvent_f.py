"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.placeToolEvents.placeToolEvent import *
from classes.tools.homeAutomationTools.placeTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceToolEvent
    target = ToolTarget(PlaceTool)