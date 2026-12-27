"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileComparisonErrors.bytesFileComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_bytesFileComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the BytesFileComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = BytesFileComparisonError
    target = BytesFileTarget()
    mothers = (FileComparisonError, BytesFileError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "bytesFileComparisonError",
        "event": "bytes file comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes file comparison error",
        "classDescription": "class contained all basic information/functinality of all bytes file comparison error of the core"
    }
