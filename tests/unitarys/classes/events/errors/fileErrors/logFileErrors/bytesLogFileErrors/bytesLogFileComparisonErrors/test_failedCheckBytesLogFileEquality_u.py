"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileComparisonErrors.failedCheckBytesLogFileEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckBytesLogFileEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesLogFileEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckBytesLogFileEquality
    target = BytesLogFileTarget()
    mothers = (FailedCheckBytesFileEquality, FailedCheckLogFileEquality, BytesLogFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "bytesLogFileComparisonError",
        "event": "failed check bytes log file equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes log file equality error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes log file equality error"
    }
