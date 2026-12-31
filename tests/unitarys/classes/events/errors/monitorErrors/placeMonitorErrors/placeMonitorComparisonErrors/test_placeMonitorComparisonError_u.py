"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorComparisonErrors.placeMonitorComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_placeMonitorComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = PlaceMonitorComparisonError
    target = PlaceMonitorTarget()
    mothers = (MonitorComparisonError, PlaceMonitorError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "placeMonitorComparisonError",
        "event": "place monitor comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of place monitor comparison error",
        "classDescription": "class contained all basic information/functinality of a place monitor comparison error"
    }