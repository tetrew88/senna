"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorComparisonErrors.incompatibleExteriorComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleExteriorComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleExteriorComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleExteriorComparison
    target = ExteriorTarget()
    mothers = (IncompatiblePlaceComparison, ExteriorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "exteriorComparisonError",
        "event": "incompatible exterior comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible exterior comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible exterior comparison error"
    }