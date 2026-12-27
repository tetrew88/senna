"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileOperationError
    target = BytesFileTarget()
    mothers = (FileOperationError, BytesFileError)
    defaultValues = {
        "fileAction": "",
        "eventType": "bytesFileOperationError",
        "event": "bytes file operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file operation error",
        "classDescription": "class contained all basic information/functinality of all bytes file operation error of the core"
    }
