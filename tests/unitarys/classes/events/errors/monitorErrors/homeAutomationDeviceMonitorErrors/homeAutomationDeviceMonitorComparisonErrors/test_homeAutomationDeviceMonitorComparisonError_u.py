"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorComparisonErrors.homeAutomationDeviceMonitorComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationDeviceMonitorComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = HomeAutomationDeviceMonitorComparisonError
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorComparisonError, HomeAutomationDeviceMonitorError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationDeviceMonitorComparisonError",
        "event": "home automation device monitor comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation device monitor comparison error",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor comparison error"
    }
