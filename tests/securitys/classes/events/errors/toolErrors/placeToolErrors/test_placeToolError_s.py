"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.placeToolErrors.placeToolError import *
from classes.tools.homeAutomationTools.placeTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceToolError
    target = ToolTarget(PlaceTool)