"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorComparisonErrors.failedCheckPlaceMonitorEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckPlaceMonitorEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPlaceMonitorEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckPlaceMonitorEquality
    target = PlaceMonitorTarget()
    mothers = (FailedCheckMonitorEquality, PlaceMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "placeMonitorComparisonError",
        "event": "failed check place monitor equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check place monitor equality error",
        "classDescription": "class contained all basic information/functinality of a failed check place monitor equality error"
    }