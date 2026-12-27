"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileNotFound
    target = BytesFileTarget()
    mothers = (FileNotFound, BytesFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "bytesFileOperationError",
        "event": "bytes file not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of bytes file not found error",
        "classDescription": "class contained all basic information/functinality of a bytes file not found error"
    }
