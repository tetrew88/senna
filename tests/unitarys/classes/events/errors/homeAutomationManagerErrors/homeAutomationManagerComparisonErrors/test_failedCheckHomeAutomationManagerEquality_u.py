"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerComparisonErrors.failedCheckHomeAutomationManagerEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckHomeAutomationManagerEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHomeAutomationManagerEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckHomeAutomationManagerEquality
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationManagerComparisonError",
        "event": "failed check home automation manager equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check home automation manager equality error",
        "classDescription": "class contained all basic information/functinality of a failed check home automation manager equality error"
    }