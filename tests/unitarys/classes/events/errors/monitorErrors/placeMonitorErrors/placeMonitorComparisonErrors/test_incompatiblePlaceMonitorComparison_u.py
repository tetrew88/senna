"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorComparisonErrors.incompatiblePlaceMonitorComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatiblePlaceMonitorComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatiblePlaceMonitorComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatiblePlaceMonitorComparison
    target = PlaceMonitorTarget()
    mothers = (IncompatibleMonitorComparison, PlaceMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "placeMonitorComparisonError",
        "event": "incompatible place monitor comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible place monitor comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible place monitor comparison error"
    }