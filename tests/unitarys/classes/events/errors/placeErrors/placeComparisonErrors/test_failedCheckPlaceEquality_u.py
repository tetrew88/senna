"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeComparisonErrors.failedCheckPlaceEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckPlaceEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPlaceEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckPlaceEquality
    target = PlaceTarget()
    mothers = (PlaceComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "placeComparisonError",
        "event": "failed check place equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check place equality error",
        "classDescription": "class contained all basic information/functinality of a failed check place equality error"
    }