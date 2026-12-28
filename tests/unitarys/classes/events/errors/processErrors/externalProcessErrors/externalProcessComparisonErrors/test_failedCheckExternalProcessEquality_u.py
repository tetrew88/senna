"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessComparisonErrors.failedCheckExternalProcessEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckExternalProcessEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckExternalProcessEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckExternalProcessEquality
    target = ExternalProcessTarget()
    mothers = (FailedCheckProcessEquality, ExternalProcessComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "externalProcessComparisonError",
        "event": "failed check external process equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check external process equality error",
        "classDescription": "class contained all basic information/functinality of a failed check external process equality error"
    }
