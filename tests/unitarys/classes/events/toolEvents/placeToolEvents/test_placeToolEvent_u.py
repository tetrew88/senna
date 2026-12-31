"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.placeToolEvents.placeToolEvent import *
from classes.tools.homeAutomationTools.placeTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceToolEvent
    target = ToolTarget(PlaceTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "placeAction": "",
        "eventType": "placeToolEvent",
        "event": "place tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place tool event",
        "classDescription": "class contained all basic information/functinality of all place tool event of the core"
    }