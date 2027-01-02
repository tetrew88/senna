"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStorageEvents.graphicThemeLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeLoaded
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "graphicThemeStorageEvent",
        "event": "graphic theme loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme loaded event",
        "classDescription": "class contained all basic information/functinality of a graphic theme loaded event"
    }
