"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorComparisonEvents.exteriorComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_exteriorComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ExteriorComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ExteriorComparisonEvent
    target = ExteriorTarget()
    mothers = (PlaceComparisonEvent, ExteriorEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "exteriorComparisonEvent",
        "event": "exterior comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior comparison event",
        "classDescription": "class contained all basic information/functinality of an exterior comparison event"
    }