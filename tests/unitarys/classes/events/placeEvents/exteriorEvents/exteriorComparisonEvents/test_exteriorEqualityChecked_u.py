"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorComparisonEvents.exteriorEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_exteriorEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ExteriorEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ExteriorEqualityChecked
    target = ExteriorTarget()
    mothers = (PlaceEqualityChecked, ExteriorComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "exteriorComparisonEvent",
        "event": "exterior equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior equality checked event",
        "classDescription": "class contained all basic information/functinality of an exterior equality checked event"
    }