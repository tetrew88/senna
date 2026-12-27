"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentComparisonErrors.failedCheckSystemComponentEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckSystemComponentEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSystemComponentEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckSystemComponentEquality
    target = SystemComponentTarget()
    mothers = (SystemComponentComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemComponentComparisonError",
        "event": "failed check system component equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check system component equality error",
        "classDescription": "class contained all basic information/functinality of a failed check system component equality error"
    }
