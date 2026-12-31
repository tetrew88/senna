"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorComparisonErrors.failedCheckPlaceMonitorDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckPlaceMonitorDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPlaceMonitorDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckPlaceMonitorDiff
    target = PlaceMonitorTarget()
    mothers = (FailedCheckMonitorDiff, PlaceMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "placeMonitorComparisonError",
        "event": "failed check place monitor diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check place monitor diff error",
        "classDescription": "class contained all basic information/functinality of a failed check place monitor diff error"
    }