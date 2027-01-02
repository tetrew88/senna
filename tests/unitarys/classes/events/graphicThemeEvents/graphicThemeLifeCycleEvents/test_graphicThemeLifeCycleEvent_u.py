"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeLifeCycleEvent
    target = GraphicThemeTarget()
    mothers = (ClassLifeCycleEvent, GraphicThemeEvent)
    defaultValues = {
        "eventType": "graphicThemeLifeCycleEvent",
        "event": "graphic theme life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme life cycle event",
        "classDescription": "class contained all basic information/functinality of a graphic theme life cycle event"
    }
