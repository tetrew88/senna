"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessComparisonErrors.failedCheckPersonAccessDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckPersonAccessDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPersonAccessDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckPersonAccessDiff
    target = PersonAccessTarget()
    mothers = (PersonAccessComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personAccessComparisonError",
        "event": "failed check person access diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check person access diff error",
        "classDescription": "class contained all basic information/functinality of a failed check person access diff error"
    }
