"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeComparisonEvents.graphicThemeEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_graphicThemeEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = GraphicThemeEqualityChecked
    target = GraphicThemeTarget()
    mothers = (GraphicThemeComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "graphicThemeComparisonEvent",
        "event": "graphic theme equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme equality checked event",
        "classDescription": "class contained all basic information/functinality of a graphic theme equality checked event"
    }
