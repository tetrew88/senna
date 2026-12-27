"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorComparisonErrors.failedCheckSystemMonitorDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckSystemMonitorDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSystemMonitorDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckSystemMonitorDiff
    target = SystemMonitorTarget()
    mothers = (FailedCheckMonitorDiff, SystemMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemMonitorComparisonError",
        "event": "failed check system monitor diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check system monitor diff error",
        "classDescription": "class contained all basic information/functinality of a failed check system monitor diff error"
    }
