"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorComparisonErrors.failedCheckMeasureMonitorEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckMeasureMonitorEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckMeasureMonitorEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckMeasureMonitorEquality
    target = MeasureMonitorTarget()
    mothers = (FailedCheckMonitorEquality, MeasureMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "measureMonitorComparisonError",
        "event": "failed check measure monitor equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check measure monitor equality error",
        "classDescription": "class contained all basic information/functinality of a failed check measure monitor equality error"
    }