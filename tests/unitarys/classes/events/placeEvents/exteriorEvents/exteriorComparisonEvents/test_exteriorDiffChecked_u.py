"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorComparisonEvents.exteriorDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_exteriorDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ExteriorDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ExteriorDiffChecked
    target = ExteriorTarget()
    mothers = (PlaceDiffChecked, ExteriorComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "exteriorComparisonEvent",
        "event": "exterior diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior diff checked event",
        "classDescription": "class contained all basic information/functinality of an exterior diff checked event"
    }