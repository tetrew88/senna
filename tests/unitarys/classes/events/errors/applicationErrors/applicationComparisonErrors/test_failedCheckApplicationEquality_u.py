"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationComparisonErrors.failedCheckApplicationEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckApplicationEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckApplicationEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckApplicationEquality
    target = ApplicationTarget()
    mothers = (ApplicationComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "applicationComparisonError",
        "event": "failed check application equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check application equality error",
        "classDescription": "class contained all basic information/functinality of a failed check application equality error"
    }
