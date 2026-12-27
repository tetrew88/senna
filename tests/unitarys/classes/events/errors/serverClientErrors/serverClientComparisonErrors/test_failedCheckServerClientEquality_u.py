"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientComparisonErrors.failedCheckServerClientEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckServerClientEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckServerClientEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckServerClientEquality
    target = ServerClientTarget()
    mothers = (ServerClientComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "serverClientComparisonError",
        "event": "failed check server client equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check server client equality error",
        "classDescription": "class contained all basic information/functinality of a failed check server client equality error"
    }
