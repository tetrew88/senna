"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolComparisonErrors.failedCheckProtocolDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckProtocolDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProtocolDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckProtocolDiff
    target = ProtocolTarget()
    mothers = (ProtocolComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "protocolComparisonError",
        "event": "failed check protocol diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check protocol diff error",
        "classDescription": "class contained all basic information/functinality of a failed check protocol diff error"
    }