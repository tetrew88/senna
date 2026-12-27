"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileWriteErrors.bytesFileWriteError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileWriteError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileWriteError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileWriteError
    target = BytesFileTarget()
    mothers = (FileWriteError, BytesFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "bytesFileWriteError",
        "event": "bytes file write error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes file write error",
        "classDescription": "class contained all basic information/functinality of all bytes file write error of the core"
    }
