"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeComparisonEvents.graphicThemeComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_graphicThemeComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = GraphicThemeComparisonEvent
    target = GraphicThemeTarget()
    mothers = (ClassComparisonEvent, GraphicThemeEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "graphicThemeComparisonEvent",
        "event": "graphic theme comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme comparison event",
        "classDescription": "class contained all basic information/functinality of a graphic theme comparison event"
    }
