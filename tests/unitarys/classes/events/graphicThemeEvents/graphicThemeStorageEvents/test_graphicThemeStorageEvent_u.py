"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStorageEvents.graphicThemeStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeStorageEvent
    target = GraphicThemeTarget()
    mothers = (ClassStorageEvent, GraphicThemeEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "graphicThemeStorageEvent",
        "event": "graphic theme storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme storage event",
        "classDescription": "class contained all basic information/functinality of a graphic theme storage event"
    }
