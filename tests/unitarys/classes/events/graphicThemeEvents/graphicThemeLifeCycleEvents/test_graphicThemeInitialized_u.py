"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeInitialized
    target = GraphicThemeTarget()
    mothers = (GraphicThemeLifeCycleEvent,)
    defaultValues = {
        "eventType": "graphicThemeLifeCycleEvent",
        "event": "graphic theme initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme initialized event",
        "classDescription": "class contained all basic information/functinality of a graphic theme initialized event"
    }
