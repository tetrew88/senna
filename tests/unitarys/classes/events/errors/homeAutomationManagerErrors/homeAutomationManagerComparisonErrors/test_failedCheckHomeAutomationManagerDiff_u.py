"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerComparisonErrors.failedCheckHomeAutomationManagerDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckHomeAutomationManagerDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHomeAutomationManagerDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckHomeAutomationManagerDiff
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationManagerComparisonError",
        "event": "failed check home automation manager diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check home automation manager diff error",
        "classDescription": "class contained all basic information/functinality of a failed check home automation manager diff error"
    }