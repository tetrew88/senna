"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeOperationEvents.graphicThemeApplied import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeApplied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeApplied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeApplied
    target = GraphicThemeTarget()
    mothers = (GraphicThemeOperationEvent,)
    defaultValues = {
        "graphicThemeAction": "apply",
        "eventType": "graphicThemeOperationEvent",
        "event": "graphic theme applied",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme applied event",
        "classDescription": "class contained all basic information/functinality of a graphic theme applied event"
    }
