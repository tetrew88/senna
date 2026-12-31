"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.placeToolErrors.placeToolError import *
from classes.tools.homeAutomationTools.placeTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceToolError
    target = ToolTarget(PlaceTool)