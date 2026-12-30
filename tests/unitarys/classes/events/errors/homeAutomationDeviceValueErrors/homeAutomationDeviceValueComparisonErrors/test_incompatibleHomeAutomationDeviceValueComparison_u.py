"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueComparisonErrors.incompatibleHomeAutomationDeviceValueComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleHomeAutomationDeviceValueComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleHomeAutomationDeviceValueComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleHomeAutomationDeviceValueComparison
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationDeviceValueComparisonError",
        "event": "incompatible home automation device value comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible home automation device value comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible home automation device value comparison error"
    }
