"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorComparisonErrors.incompatibleHomeAutomationDeviceMonitorComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleHomeAutomationDeviceMonitorComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleHomeAutomationDeviceMonitorComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleHomeAutomationDeviceMonitorComparison
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (IncompatibleMonitorComparison, HomeAutomationDeviceMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationDeviceMonitorComparisonError",
        "event": "incompatible home automation device monitor comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible home automation device monitor comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible home automation device monitor comparison error"
    }
