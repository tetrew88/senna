"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeComparisonEvents.placeEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_placeEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the PlaceEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = PlaceEqualityChecked
    target = PlaceTarget()
    mothers = (PlaceComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "placeComparisonEvent",
        "event": "place equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place equality checked event",
        "classDescription": "class contained all basic information/functinality of a place equality checked event"
    }