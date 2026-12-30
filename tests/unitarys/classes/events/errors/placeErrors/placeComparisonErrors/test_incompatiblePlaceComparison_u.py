"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeComparisonErrors.incompatiblePlaceComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatiblePlaceComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatiblePlaceComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatiblePlaceComparison
    target = PlaceTarget()
    mothers = (PlaceComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "placeComparisonError",
        "event": "incompatible place comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible place comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible place comparison error"
    }