"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorComparisonErrors.failedCheckExteriorEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckExteriorEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckExteriorEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckExteriorEquality
    target = ExteriorTarget()
    mothers = (FailedCheckPlaceEquality, ExteriorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "exteriorComparisonError",
        "event": "failed check exterior equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check exterior equality error",
        "classDescription": "class contained all basic information/functinality of a failed check exterior equality error"
    }