"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueComparisonErrors.failedCheckHomeAutomationDeviceValueEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckHomeAutomationDeviceValueEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHomeAutomationDeviceValueEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckHomeAutomationDeviceValueEquality
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationDeviceValueComparisonError",
        "event": "failed check home automation device value equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check home automation device value equality error",
        "classDescription": "class contained all basic information/functinality of a failed check home automation device value equality error"
    }
