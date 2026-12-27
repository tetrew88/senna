"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComparisonErrors.failedCheckSystemEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckSystemEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSystemEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckSystemEquality
    target = SystemTarget()
    mothers = (SystemComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemComparisonError",
        "event": "failed check system equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check system equality error",
        "classDescription": "class contained all basic information/functinality of a failed check system equality error"
    }
