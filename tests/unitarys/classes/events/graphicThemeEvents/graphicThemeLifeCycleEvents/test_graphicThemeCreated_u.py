"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeCreated
    target = GraphicThemeTarget()
    mothers = (GraphicThemeLifeCycleEvent,)
    defaultValues = {
        "eventType": "graphicThemeLifeCycleEvent",
        "event": "graphic theme created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme created event",
        "classDescription": "class contained all basic information/functinality of a graphic theme created event"
    }
