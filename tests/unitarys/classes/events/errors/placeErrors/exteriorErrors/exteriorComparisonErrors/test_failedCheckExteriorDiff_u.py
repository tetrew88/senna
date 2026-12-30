"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorComparisonErrors.failedCheckExteriorDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckExteriorDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckExteriorDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckExteriorDiff
    target = ExteriorTarget()
    mothers = (FailedCheckPlaceDiff, ExteriorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "exteriorComparisonError",
        "event": "failed check exterior diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check exterior diff error",
        "classDescription": "class contained all basic information/functinality of a failed check exterior diff error"
    }