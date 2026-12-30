"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueComparisonErrors.homeAutomationDeviceValueComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationDeviceValueComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = HomeAutomationDeviceValueComparisonError
    target = HomeAutomationDeviceValueTarget()
    mothers = (ClassComparisonError, HomeAutomationDeviceValueError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationDeviceValueComparisonError",
        "event": "home automation device value comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation device value comparison error",
        "classDescription": "class contained all basic information/functinality of all home automation device value comparison error of the core"
    }
