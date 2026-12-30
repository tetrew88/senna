"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerComparisonErrors.incompatibleHomeAutomationManagerComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleHomeAutomationManagerComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleHomeAutomationManagerComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleHomeAutomationManagerComparison
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationManagerComparisonError",
        "event": "incompatible home automation manager comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible home automation manager comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible home automation manager comparison error"
    }