"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileWriteErrors.invalidBytesFileData import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidBytesFileData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidBytesFileData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidBytesFileData
    target = BytesFileTarget()
    mothers = (BytesFileWriteError,)
    defaultValues = {
        "fileAction": "write",
        "eventType": "bytesFileWriteError",
        "event": "invalid bytes file data",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid bytes file data error",
        "classDescription": "class contained all basic information/functinality of a invalid bytes file data error"
    }
