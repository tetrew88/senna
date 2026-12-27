"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileComparisonErrors.failedCheckBytesFileDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckBytesFileDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBytesFileDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckBytesFileDiff
    target = BytesFileTarget()
    mothers = (FailedCheckFileDiff, BytesFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "bytesFileComparisonError",
        "event": "failed check bytes file diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bytes file diff error",
        "classDescription": "class contained all basic information/functinality of a failed check bytes file diff error"
    }
