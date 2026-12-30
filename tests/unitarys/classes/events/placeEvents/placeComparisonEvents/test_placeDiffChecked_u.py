"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeComparisonEvents.placeDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_placeDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the PlaceDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = PlaceDiffChecked
    target = PlaceTarget()
    mothers = (PlaceComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "placeComparisonEvent",
        "event": "place diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place diff checked event",
        "classDescription": "class contained all basic information/functinality of a place diff checked event"
    }