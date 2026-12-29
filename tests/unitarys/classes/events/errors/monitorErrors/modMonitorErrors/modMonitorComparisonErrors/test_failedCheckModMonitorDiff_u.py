"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorComparisonErrors.failedCheckModMonitorDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckModMonitorDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckModMonitorDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckModMonitorDiff
    target = ModMonitorTarget()
    mothers = (FailedCheckMonitorDiff, ModMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "modMonitorComparisonError",
        "event": "failed check mod monitor diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check mod monitor diff error",
        "classDescription": "class contained all basic information/functinality of a failed check mod monitor diff error"
    }
