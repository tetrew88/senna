"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeComparisonEvents.graphicThemeDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_graphicThemeDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = GraphicThemeDiffChecked
    target = GraphicThemeTarget()
    mothers = (GraphicThemeComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "graphicThemeComparisonEvent",
        "event": "graphic theme diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme diff checked event",
        "classDescription": "class contained all basic information/functinality of a graphic theme diff checked event"
    }
