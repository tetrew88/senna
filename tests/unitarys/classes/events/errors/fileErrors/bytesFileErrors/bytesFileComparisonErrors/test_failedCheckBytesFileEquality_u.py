"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileComparisonErrors.failedCheckBytesFileEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckBytesFileEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesFileEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckBytesFileEquality
    target = BytesFileTarget()
    mothers = (FailedCheckFileEquality, BytesFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "bytesFileComparisonError",
        "event": "failed check bytes file equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes file equality error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes file equality error"
    }
