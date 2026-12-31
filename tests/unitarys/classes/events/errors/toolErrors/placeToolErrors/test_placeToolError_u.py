"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.placeToolErrors.placeToolError import *
from classes.tools.homeAutomationTools.placeTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceToolError
    target = ToolTarget(PlaceTool)
    mothers = (PlaceToolEvent, ToolError)
    defaultValues = {
        "placeAction": "",
        "eventType": "placeToolError",
        "event": "place tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place tool error",
        "classDescription": "class contained all basic information/functinality of all place tool error of the core"
    }