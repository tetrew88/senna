"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeComparisonErrors.placeComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_placeComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the PlaceComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = PlaceComparisonError
    target = PlaceTarget()
    mothers = (ClassComparisonError, PlaceError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "placeComparisonError",
        "event": "place comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of place comparison error",
        "classDescription": "class contained all basic information/functinality of all place comparison error of the core"
    }