"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceComparisonErrors.incompatibleHomeAutomationDeviceComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleHomeAutomationDeviceComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleHomeAutomationDeviceComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleHomeAutomationDeviceComparison
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationDeviceComparisonError",
        "event": "incompatible home automation device comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible home automation device comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible home automation device comparison error"
    }
