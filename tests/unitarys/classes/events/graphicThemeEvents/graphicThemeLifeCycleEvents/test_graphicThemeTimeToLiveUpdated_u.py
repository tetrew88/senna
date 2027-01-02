"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeTimeToLiveUpdated
    target = GraphicThemeTarget()
    mothers = (GraphicThemeLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "graphicThemeLifeCycleEvent",
        "event": "graphic theme time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme time to live updated event",
        "classDescription": "class contained all basic information/functinality of a graphic theme time to live updated event"
    }
