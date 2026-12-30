"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorComparisonErrors.failedCheckHomeAutomationDeviceMonitorDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckHomeAutomationDeviceMonitorDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHomeAutomationDeviceMonitorDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckHomeAutomationDeviceMonitorDiff
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedCheckMonitorDiff, HomeAutomationDeviceMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationDeviceMonitorComparisonError",
        "event": "failed check home automation device monitor diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check home automation device monitor diff error",
        "classDescription": "class contained all basic information/functinality of a failed check home automation device monitor diff error"
    }
