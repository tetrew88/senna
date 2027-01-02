"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceComparisonErrors.failedCheckPersonPreferenceDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckPersonPreferenceDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPersonPreferenceDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckPersonPreferenceDiff
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personPreferenceComparisonError",
        "event": "failed check person preference diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check person preference diff error",
        "classDescription": "class contained all basic information/functinality of a failed check person preference diff error"
    }
