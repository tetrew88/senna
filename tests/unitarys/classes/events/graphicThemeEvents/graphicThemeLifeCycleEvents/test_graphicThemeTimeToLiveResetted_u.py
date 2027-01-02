"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeTimeToLiveResetted
    target = GraphicThemeTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (GraphicThemeTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "graphicThemeLifeCycleEvent",
        "event": "graphic theme time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a graphic theme time to live resetted event"
    }
