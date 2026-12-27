"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemComparisonErrors.failedCheckOperatingSystemEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckOperatingSystemEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckOperatingSystemEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckOperatingSystemEquality
    target = OperatingSystemTarget()
    mothers = (FailedCheckSystemComponentEquality, OperatingSystemComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "operatingSystemComparisonError",
        "event": "failed check operating system equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check operating system equality error",
        "classDescription": "class contained all basic information/functinality of a failed check operating system equality error"
    }
