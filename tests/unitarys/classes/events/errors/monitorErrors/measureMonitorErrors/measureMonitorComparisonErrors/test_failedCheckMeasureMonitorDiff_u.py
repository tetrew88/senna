"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorComparisonErrors.failedCheckMeasureMonitorDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckMeasureMonitorDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckMeasureMonitorDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckMeasureMonitorDiff
    target = MeasureMonitorTarget()
    mothers = (FailedCheckMonitorDiff, MeasureMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "measureMonitorComparisonError",
        "event": "failed check measure monitor diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check measure monitor diff error",
        "classDescription": "class contained all basic information/functinality of a failed check measure monitor diff error"
    }