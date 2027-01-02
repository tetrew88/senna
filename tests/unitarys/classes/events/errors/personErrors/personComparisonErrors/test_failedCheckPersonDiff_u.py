"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personComparisonErrors.failedCheckPersonDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckPersonDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPersonDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckPersonDiff
    target = PersonTarget()
    mothers = (PersonComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personComparisonError",
        "event": "failed check person diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check person diff error",
        "classDescription": "class contained all basic information/functinality of a failed check person diff error"
    }
