"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorComparisonErrors.failedCheckHomeAutomationDeviceMonitorEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckHomeAutomationDeviceMonitorEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHomeAutomationDeviceMonitorEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckHomeAutomationDeviceMonitorEquality
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedCheckMonitorEquality, HomeAutomationDeviceMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationDeviceMonitorComparisonError",
        "event": "failed check home automation device monitor equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check home automation device monitor equality error",
        "classDescription": "class contained all basic information/functinality of a failed check home automation device monitor equality error"
    }
