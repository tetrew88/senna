"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerComparisonErrors.homeAutomationManagerComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationManagerComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = HomeAutomationManagerComparisonError
    target = HomeAutomationManagerTarget()
    mothers = (ClassComparisonError, HomeAutomationManagerError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationManagerComparisonError",
        "event": "home automation manager comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation manager comparison error",
        "classDescription": "class contained all basic information/functinality of all home automation manager comparison error of the core"
    }