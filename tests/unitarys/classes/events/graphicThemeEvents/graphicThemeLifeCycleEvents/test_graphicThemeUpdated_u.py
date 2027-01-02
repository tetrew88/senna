"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeUpdated
    target = GraphicThemeTarget()
    mothers = (GraphicThemeLifeCycleEvent,)
    defaultValues = {
        "eventType": "graphicThemeLifeCycleEvent",
        "event": "graphic theme updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme updated event",
        "classDescription": "class contained all basic information/functinality of a graphic theme updated event"
    }
