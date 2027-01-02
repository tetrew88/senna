"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personComparisonErrors.failedCheckPersonEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckPersonEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPersonEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckPersonEquality
    target = PersonTarget()
    mothers = (PersonComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personComparisonError",
        "event": "failed check person equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check person equality error",
        "classDescription": "class contained all basic information/functinality of a failed check person equality error"
    }
