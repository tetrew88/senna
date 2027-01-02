"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceComparisonErrors.failedCheckPersonPreferenceEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckPersonPreferenceEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPersonPreferenceEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckPersonPreferenceEquality
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personPreferenceComparisonError",
        "event": "failed check person preference equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check person preference equality error",
        "classDescription": "class contained all basic information/functinality of a failed check person preference equality error"
    }
