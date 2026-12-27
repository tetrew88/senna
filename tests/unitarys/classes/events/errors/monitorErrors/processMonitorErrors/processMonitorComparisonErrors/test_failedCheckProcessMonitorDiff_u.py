"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorComparisonErrors.failedCheckProcessMonitorDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckProcessMonitorDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProcessMonitorDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckProcessMonitorDiff
    target = ProcessMonitorTarget()
    mothers = (FailedCheckMonitorDiff, ProcessMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "processMonitorComparisonError",
        "event": "failed check process monitor diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check process monitor diff error",
        "classDescription": "class contained all basic information/functinality of a failed check process monitor diff error"
    }
