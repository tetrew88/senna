"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceComparisonErrors.failedCheckHomeAutomationDeviceDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckHomeAutomationDeviceDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHomeAutomationDeviceDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckHomeAutomationDeviceDiff
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationDeviceComparisonError",
        "event": "failed check home automation device diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check home automation device diff error",
        "classDescription": "class contained all basic information/functinality of a failed check home automation device diff error"
    }
