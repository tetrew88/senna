"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeComparisonErrors.failedCheckPlaceDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckPlaceDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPlaceDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckPlaceDiff
    target = PlaceTarget()
    mothers = (PlaceComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "placeComparisonError",
        "event": "failed check place diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check place diff error",
        "classDescription": "class contained all basic information/functinality of a failed check place diff error"
    }