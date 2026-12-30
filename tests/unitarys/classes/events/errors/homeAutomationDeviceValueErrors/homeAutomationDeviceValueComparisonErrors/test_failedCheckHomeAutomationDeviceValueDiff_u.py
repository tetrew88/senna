"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueComparisonErrors.failedCheckHomeAutomationDeviceValueDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckHomeAutomationDeviceValueDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHomeAutomationDeviceValueDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckHomeAutomationDeviceValueDiff
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationDeviceValueComparisonError",
        "event": "failed check home automation device value diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check home automation device value diff error",
        "classDescription": "class contained all basic information/functinality of a failed check home automation device value diff error"
    }
