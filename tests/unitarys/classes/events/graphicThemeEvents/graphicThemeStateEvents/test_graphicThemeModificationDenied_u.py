"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemeModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeModificationDenied
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "graphicThemeStateEvent",
        "event": "graphic theme modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of graphic theme modification denied event",
        "classDescription": "class contained all basic information/functinality of a graphic theme modification denied event"
    }
