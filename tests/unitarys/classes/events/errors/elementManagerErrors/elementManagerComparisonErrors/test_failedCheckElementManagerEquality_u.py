"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerComparisonErrors.failedCheckElementManagerEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckElementManagerEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckElementManagerEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckElementManagerEquality
    target = ElementManagerTarget()
    mothers = (ElementManagerComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "elementManagerComparisonError",
        "event": "failed check element manager equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check element manager equality error",
        "classDescription": "class contained all basic information/functinality of a failed check element manager equality error"
    }