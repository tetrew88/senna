"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceComparisonErrors.homeAutomationDeviceComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationDeviceComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = HomeAutomationDeviceComparisonError
    target = HomeAutomationDeviceTarget()
    mothers = (ClassComparisonError, HomeAutomationDeviceError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationDeviceComparisonError",
        "event": "home automation device comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation device comparison error",
        "classDescription": "class contained all basic information/functinality of all home automation device comparison error of the core"
    }
