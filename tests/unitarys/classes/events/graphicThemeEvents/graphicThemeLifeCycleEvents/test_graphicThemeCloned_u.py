"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeLifeCycleEvents.graphicThemeCloned import *
from tests.commons.commonOperationTests_u import *

class Test_graphicThemeCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = GraphicThemeCloned
    target = GraphicThemeTarget()
    mothers = (GraphicThemeLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "graphicThemeLifeCycleEvent",
        "event": "graphic theme cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme cloned event",
        "classDescription": "class contained all basic information/functinality of a graphic theme cloned event"
    }
